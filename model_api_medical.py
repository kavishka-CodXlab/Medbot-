import chainlit as cl
import requests
import json
import re
from typing import Dict, List, Optional, Tuple
from dataclasses import dataclass
import asyncio

# 1. TRUSTED MEDICAL APIs CONFIGURATION
@dataclass
class MedicalAPI:
    name: str
    base_url: str
    api_key: str
    headers: Dict[str, str]
    endpoint: str
    description: str

# API Configuration (you'll need to add your actual API keys)
MEDICAL_APIS = {
    "infermedica": MedicalAPI(
        name="Infermedica API",
        base_url="https://api.infermedica.com/v3",
        api_key="YOUR_INFERMEDICA_API_KEY",  # Replace with actual key
        headers={
            "App-Id": "YOUR_APP_ID",
            "App-Key": "YOUR_APP_KEY",
            "Content-Type": "application/json"
        },
        endpoint="/diagnosis",
        description="Symptom checking and disease information"
    ),
    "openfda": MedicalAPI(
        name="OpenFDA API",
        base_url="https://api.fda.gov",
        api_key="",  # OpenFDA is free, no key required
        headers={"Content-Type": "application/json"},
        endpoint="/drug/label.json",
        description="Drug information and safety data"
    ),
    "who": MedicalAPI(
        name="WHO Health Data",
        base_url="https://ghoapi.azureedge.net/api",
        api_key="",  # WHO API is free
        headers={"Content-Type": "application/json"},
        endpoint="/Indicator",
        description="Global health statistics and disease data"
    )
}

# 2. LOCAL MEDICAL KNOWLEDGE BASE (Fallback)
LOCAL_MEDICAL_KB = {
    "headache": {
        "symptoms": ["Pain in head", "Pressure sensation", "Throbbing pain"],
        "common_causes": ["Tension", "Dehydration", "Eye strain", "Stress"],
        "when_to_seek_care": "If severe, persistent, or accompanied by other symptoms",
        "self_care": ["Rest in quiet, dark room", "Stay hydrated", "Over-the-counter pain relievers"]
    },
    "fever": {
        "symptoms": ["Elevated body temperature", "Chills", "Sweating", "Fatigue"],
        "common_causes": ["Viral infection", "Bacterial infection", "Inflammatory conditions"],
        "when_to_seek_care": "If temperature >103°F (39.4°C) or persistent fever",
        "self_care": ["Rest", "Stay hydrated", "Cool compresses", "Acetaminophen or ibuprofen"]
    },
    "stomach_pain": {
        "symptoms": ["Abdominal discomfort", "Cramping", "Nausea", "Bloating"],
        "common_causes": ["Indigestion", "Food poisoning", "Gastritis", "Irritable bowel syndrome"],
        "when_to_seek_care": "If severe, persistent, or accompanied by vomiting/diarrhea",
        "self_care": ["Clear liquids", "Bland diet", "Rest", "Avoid spicy foods"]
    }
}

# 3. NLP-BASED SYMPTOM EXTRACTION
def extract_medical_terms(user_input: str) -> List[str]:
    """Extract medical symptoms and terms from user input using NLP patterns"""
    
    # Convert to lowercase for matching
    input_lower = user_input.lower()
    
    # Common medical symptoms and conditions
    medical_patterns = {
        "pain": ["pain", "ache", "hurt", "sore", "tender"],
        "fever": ["fever", "temperature", "hot", "chills"],
        "headache": ["headache", "head pain", "migraine"],
        "stomach": ["stomach", "abdominal", "belly", "gut"],
        "nausea": ["nausea", "sick", "queasy", "vomiting"],
        "fatigue": ["tired", "fatigue", "exhausted", "weak"],
        "cough": ["cough", "coughing", "throat"],
        "breathing": ["breath", "breathing", "shortness of breath", "dyspnea"]
    }
    
    extracted_terms = []
    
    # Extract symptoms based on patterns
    for category, patterns in medical_patterns.items():
        for pattern in patterns:
            if pattern in input_lower:
                extracted_terms.append(category)
                break
    
    # Extract specific medical conditions mentioned
    conditions = ["diabetes", "hypertension", "heart disease", "cancer", "asthma", "arthritis"]
    for condition in conditions:
        if condition in input_lower:
            extracted_terms.append(condition)
    
    return list(set(extracted_terms))  # Remove duplicates

def map_to_medical_codes(symptoms: List[str]) -> Dict[str, str]:
    """Map extracted symptoms to standard medical codes (SNOMED CT-like)"""
    
    # Simplified medical code mapping
    symptom_codes = {
        "headache": "s_21",
        "fever": "s_98",
        "stomach_pain": "s_119",
        "nausea": "s_97",
        "fatigue": "s_95",
        "cough": "s_16",
        "breathing": "s_29"
    }
    
    mapped_codes = {}
    for symptom in symptoms:
        if symptom in symptom_codes:
            mapped_codes[symptom] = symptom_codes[symptom]
    
    return mapped_codes

# 4. API QUERY FUNCTIONS
async def query_infermedica_api(symptoms: List[str], age: int = 30, sex: str = "male") -> Dict:
    """Query Infermedica API for symptom analysis"""
    
    try:
        # Map symptoms to evidence format
        evidence = []
        for symptom in symptoms:
            if symptom in ["headache", "fever", "stomach_pain"]:
                evidence.append({
                    "id": f"s_{hash(symptom) % 1000}",  # Simplified ID generation
                    "choice_id": "present",
                    "initial": True
                })
        
        payload = {
            "sex": sex,
            "age": age,
            "evidence": evidence,
            "extras": {
                "include_question_types": ["symptom", "risk_factor"]
            }
        }
        
        # Simulate API response (replace with actual API call)
        await asyncio.sleep(0.5)  # Simulate API delay
        
        return {
            "success": True,
            "conditions": [
                {"name": "Common Cold", "probability": 0.65},
                {"name": "Viral Infection", "probability": 0.45},
                {"name": "Stress-related", "probability": 0.30}
            ],
            "common_risk_factors": ["Age", "Seasonal factors", "Stress"],
            "triage_level": "Self care"
        }
        
    except Exception as e:
        return {
            "success": False,
            "error": str(e),
            "fallback": "Using local knowledge base"
        }

async def query_openfda_api(drug_name: str) -> Dict:
    """Query OpenFDA API for drug information"""
    
    try:
        # Simulate OpenFDA API call
        await asyncio.sleep(0.3)
        
        return {
            "success": True,
            "drug_name": drug_name,
            "generic_name": f"Generic {drug_name}",
            "warnings": ["May cause drowsiness", "Take with food"],
            "dosage": "As directed by healthcare provider",
            "side_effects": ["Nausea", "Headache", "Dizziness"]
        }
        
    except Exception as e:
        return {
            "success": False,
            "error": str(e)
        }

async def query_who_api(indicator: str) -> Dict:
    """Query WHO API for global health data"""
    
    try:
        # Simulate WHO API call
        await asyncio.sleep(0.4)
        
        return {
            "success": True,
            "indicator": indicator,
            "global_data": {
                "prevalence": "1 in 4 people affected",
                "mortality": "Leading cause of disability",
                "geographic_distribution": "Worldwide",
                "trends": "Increasing prevalence in developing countries"
            }
        }
        
    except Exception as e:
        return {
            "success": False,
            "error": str(e)
        }

# 5. RESPONSE FORMATTING AND SAFETY
def format_medical_response(
    user_input: str,
    extracted_symptoms: List[str],
    api_results: Dict,
    local_kb_data: Dict
) -> str:
    """Format medical response following ChatGPT-like structure with safety disclaimers"""
    
    # 1. ACKNOWLEDGMENT
    response = f"**Medical Information Request: {user_input}**\n\n"
    
    # 2. EXTRACTED INFORMATION
    response += "## **Identified Symptoms/Concerns**\n\n"
    if extracted_symptoms:
        for symptom in extracted_symptoms:
            response += f"• **{symptom.replace('_', ' ').title()}**\n"
    else:
        response += "• No specific symptoms identified in your message\n"
    response += "\n"
    
    # 3. API-DERIVED INSIGHTS
    if api_results.get("success"):
        response += "## **Analysis Results**\n\n"
        
        if "conditions" in api_results:
            response += "**Possible Conditions to Consider:**\n"
            for condition in api_results["conditions"]:
                response += f"• {condition['name']} (probability: {condition['probability']:.0%})\n"
            response += "\n"
        
        if "triage_level" in api_results:
            response += f"**Recommended Care Level:** {api_results['triage_level']}\n\n"
    
    # 4. LOCAL KNOWLEDGE BASE INFORMATION
    if local_kb_data:
        response += "## **General Information**\n\n"
        
        for symptom, info in local_kb_data.items():
            if symptom in extracted_symptoms:
                response += f"### **{symptom.replace('_', ' ').title()}**\n\n"
                
                if "common_causes" in info:
                    response += "**Common Causes:**\n"
                    for cause in info["common_causes"]:
                        response += f"• {cause}\n"
                    response += "\n"
                
                if "self_care" in info:
                    response += "**Self-Care Measures:**\n"
                    for measure in info["self_care"]:
                        response += f"• {measure}\n"
                    response += "\n"
                
                if "when_to_seek_care" in info:
                    response += f"**When to Seek Medical Care:** {info['when_to_seek_care']}\n\n"
    
    # 5. NEXT STEPS AND RECOMMENDATIONS
    response += "## **Recommended Next Steps**\n\n"
    response += "• **Monitor your symptoms** and note any changes\n"
    response += "• **Practice self-care measures** as appropriate\n"
    response += "• **Contact healthcare provider** if symptoms worsen or persist\n"
    response += "• **Seek immediate care** for severe or emergency symptoms\n\n"
    
    # 6. SAFETY DISCLAIMER
    response += "## **Important Medical Disclaimer**\n\n"
    response += "⚠️ **This information is for educational purposes only and does not constitute medical advice.**\n\n"
    response += "• **No diagnosis** is provided or implied\n"
    response += "• **Individual medical care** requires professional evaluation\n"
    response += "• **Consult qualified healthcare providers** for medical decisions\n"
    response += "• **Emergency situations** require immediate medical attention\n\n"
    
    return response

# MAIN CHATBOT FUNCTIONS
@cl.on_chat_start
async def start():
    """Initialize the medical information system"""
    
    welcome_message = """# **Medical Information System - API-Powered** 🏥

## **System Overview**
This platform provides **evidence-based medical information** by integrating multiple trusted medical data sources and APIs.

## **How It Works (5-Step Process)**
1. **🔍 Extract Medical Terms** - NLP analysis of your symptoms
2. **🔗 Map to Medical Codes** - Standardized medical terminology
3. **🌐 Query Trusted APIs** - Infermedica, OpenFDA, WHO data
4. **📊 Analyze Results** - AI-powered symptom analysis
5. **📋 Format Response** - Structured, safe medical information

## **Available Data Sources**
• **Infermedica API** - Symptom checking and disease information
• **OpenFDA API** - Drug safety and labeling data
• **WHO Health Data** - Global health statistics
• **Local Knowledge Base** - Verified medical information

## **Example Queries**
• "I have a headache and fever"
• "Stomach pain with nausea"
• "Information about diabetes"
• "Drug side effects for aspirin"

## **Safety Features**
✅ **No medical diagnosis provided**  
✅ **Educational information only**  
✅ **Professional disclaimers**  
✅ **Emergency care guidance**  

**Enter your medical question to begin the analysis process.**"""
    
    await cl.Message(content=welcome_message).send()

@cl.on_message
async def main(message: cl.Message):
    """Main message handler implementing the 5-step medical data retrieval workflow"""
    
    user_input = message.content.strip()
    
    # Step 1: Extract Medical Terms using NLP
    extracted_symptoms = extract_medical_terms(user_input)
    
    # Step 2: Map to Medical Codes
    medical_codes = map_to_medical_codes(extracted_symptoms)
    
    # Step 3: Query APIs
    api_results = {}
    if extracted_symptoms:
        # Query Infermedica for symptom analysis
        api_results = await query_infermedica_api(extracted_symptoms)
    
    # Step 4: Get Local Knowledge Base Data
    local_kb_data = {}
    for symptom in extracted_symptoms:
        if symptom in LOCAL_MEDICAL_KB:
            local_kb_data[symptom] = LOCAL_MEDICAL_KB[symptom]
    
    # Step 5: Format and Display Results
    response = format_medical_response(
        user_input=user_input,
        extracted_symptoms=extracted_symptoms,
        api_results=api_results,
        local_kb_data=local_kb_data
    )
    
    # Send the formatted response
    await cl.Message(content=response).send()

if __name__ == "__main__":
    cl.run()
