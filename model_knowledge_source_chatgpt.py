import chainlit as cl
import asyncio
import requests
import json
from typing import Dict, List, Optional, Tuple
from dataclasses import dataclass

# Knowledge source mapping for different question types
KNOWLEDGE_SOURCE_MAPPING = {
    "definitions_explanations": {
        "sources": [
            "Medical Encyclopedias (MedlinePlus, NHS.uk, Mayo Clinic)",
            "WHO Condition Overviews",
            "Internal Knowledge Base"
        ],
        "why": "These sources are simple, accurate, and give standard definitions",
        "examples": ["What is asthma?", "Define diabetes", "Tell me about hypertension"]
    },
    
    "causes_etiology": {
        "sources": [
            "CDC/WHO Fact Sheets",
            "Infectious Disease Guidelines",
            "Trusted Educational Sources (Johns Hopkins, Cleveland Clinic)"
        ],
        "why": "Causes are straightforward facts well-documented in official sources",
        "examples": ["What causes tuberculosis?", "Why do people get diabetes?", "What leads to heart disease?"]
    },
    
    "symptoms": {
        "sources": [
            "WHO/CDC Symptom Lists",
            "Public Health Portals",
            "Mayo Clinic & MedlinePlus"
        ],
        "why": "Symptoms are standardized and often listed in bullet format in official health sources",
        "examples": ["What are the symptoms of dengue?", "How do you know if you have diabetes?", "Warning signs of cancer"]
    },
    
    "prevention": {
        "sources": [
            "WHO Travel Health Guides",
            "CDC Yellow Book (Disease Prevention)",
            "NHS/Government Health Advisory Pages"
        ],
        "why": "Prevention strategies are updated by global health bodies",
        "examples": ["How can I prevent malaria?", "How to avoid heart disease?", "Prevention of diabetes"]
    },
    
    "treatment_management": {
        "sources": [
            "General Clinical Guidelines (WHO, NICE, American Heart Association)",
            "Health Education Sites (Mayo Clinic, MedlinePlus)"
        ],
        "why": "General management info is safe, but never specific drugs/doses",
        "examples": ["How is hypertension treated?", "Treatment for diabetes", "How to manage asthma"]
    },
    
    "complications_risks": {
        "sources": [
            "WHO & CDC Fact Sheets on Complications",
            "Medical Reference Sites (Mayo Clinic, Cleveland Clinic)"
        ],
        "why": "Complications are widely documented and safe to explain",
        "examples": ["What happens if diabetes is untreated?", "Complications of hypertension", "Risks of untreated cancer"]
    },
    
    "comparisons": {
        "sources": [
            "Health.gov Comparison Pages",
            "Mayo Clinic/NHS Disease Comparisons",
            "CDC Seasonal Flu vs Cold Info"
        ],
        "why": "Comparison data is available from official health comparison pages",
        "examples": ["What is the difference between cold and flu?", "Compare Type 1 and Type 2 diabetes"]
    },
    
    "lifestyle_diet_selfcare": {
        "sources": [
            "Dietary Guidelines (WHO Nutrition Guidelines, American Heart Association, NHS Diet Pages)",
            "Public Health Organizations",
            "Registered Dietitian Associations"
        ],
        "why": "Lifestyle advice comes from official dietary and health guidelines",
        "examples": ["What foods are good for cholesterol?", "Lifestyle changes for diabetes", "Exercise recommendations"]
    }
}

# Trusted medical knowledge sources with their data
TRUSTED_MEDICAL_SOURCES = {
    "who": {
        "name": "World Health Organization (WHO)",
        "description": "Global health authority providing condition overviews, guidelines, and fact sheets",
        "data_types": ["definitions", "causes", "symptoms", "prevention", "complications", "global_statistics"],
        "reliability": "Highest - Official UN health agency"
    },
    
    "cdc": {
        "name": "Centers for Disease Control and Prevention (CDC)",
        "description": "US national public health institute providing disease information and prevention guidelines",
        "data_types": ["symptoms", "causes", "prevention", "treatment_guidelines", "complications", "risk_factors"],
        "reliability": "Highest - Official US health agency"
    },
    
    "mayo_clinic": {
        "name": "Mayo Clinic",
        "description": "Leading medical center providing comprehensive health information and education",
        "data_types": ["definitions", "symptoms", "causes", "treatment", "prevention", "lifestyle_advice"],
        "reliability": "Very High - Leading medical institution"
    },
    
    "nhs": {
        "name": "National Health Service (NHS)",
        "description": "UK's publicly funded healthcare system providing health information and guidelines",
        "data_types": ["definitions", "symptoms", "treatment", "prevention", "lifestyle", "self_care"],
        "reliability": "Very High - Official UK health service"
    },
    
    "medlineplus": {
        "name": "MedlinePlus",
        "description": "NIH's consumer health information resource with reliable medical content",
        "data_types": ["definitions", "symptoms", "causes", "treatment", "prevention", "complications"],
        "reliability": "High - NIH-funded resource"
    }
}

# Comprehensive medical knowledge base organized by source and question type
MEDICAL_KNOWLEDGE_BASE = {
    "diabetes": {
        "definitions_explanations": {
            "who": "Diabetes is a chronic disease that occurs when the pancreas does not produce enough insulin or when the body cannot effectively use the insulin it produces.",
            "cdc": "Diabetes is a chronic health condition that affects how your body turns food into energy.",
            "mayo_clinic": "Diabetes mellitus refers to a group of diseases that affect how your body uses blood sugar (glucose).",
            "nhs": "Diabetes is a lifelong condition that causes a person's blood sugar level to become too high.",
            "medlineplus": "Diabetes is a disease in which your blood glucose, or blood sugar, levels are too high."
        },
        "causes_etiology": {
            "who": "Type 1 diabetes is caused by an autoimmune reaction that destroys the cells in the pancreas that make insulin. Type 2 diabetes is caused by several factors including genetics, lifestyle factors, and obesity.",
            "cdc": "Type 1 diabetes is thought to be caused by an autoimmune reaction that destroys the cells in the pancreas that make insulin. Type 2 diabetes develops over many years and is related to lifestyle factors such as physical inactivity and poor diet.",
            "mayo_clinic": "The exact cause of Type 1 diabetes is unknown. Type 2 diabetes is primarily the result of insulin resistance and genetics."
        },
        "symptoms": {
            "who": "Common symptoms include increased thirst, frequent urination, increased hunger, unexplained weight loss, fatigue, and blurred vision.",
            "cdc": "Symptoms of diabetes include increased thirst and urination, increased hunger, fatigue, blurred vision, numbness or tingling in the feet or hands, sores that do not heal, and unexplained weight loss.",
            "mayo_clinic": "Diabetes symptoms depend on how high your blood sugar is. Some people may not have symptoms, especially if they have prediabetes or Type 2 diabetes."
        },
        "prevention": {
            "who": "Type 1 diabetes cannot be prevented. Type 2 diabetes can be prevented through healthy eating, regular physical activity, maintaining a healthy weight, and avoiding tobacco use.",
            "cdc": "You can prevent or delay Type 2 diabetes by losing weight, eating healthy food, and being active.",
            "nhs": "Type 2 diabetes can be prevented by eating a healthy, balanced diet, exercising regularly, and maintaining a healthy weight."
        },
        "treatment_management": {
            "who": "Diabetes treatment includes healthy eating, physical activity, blood glucose monitoring, and medication when necessary.",
            "cdc": "Diabetes management includes healthy eating, physical activity, blood glucose monitoring, and taking diabetes medicines if prescribed.",
            "mayo_clinic": "Diabetes treatment depends on the type. Type 1 diabetes is treated with insulin, diet, and exercise. Type 2 diabetes is treated with diet, exercise, and sometimes medication."
        },
        "complications_risks": {
            "who": "Diabetes can lead to serious complications including heart disease, stroke, kidney failure, blindness, and lower limb amputation.",
            "cdc": "Diabetes can cause serious health problems including heart disease, stroke, kidney disease, eye problems, dental disease, nerve damage, and foot problems.",
            "mayo_clinic": "Long-term complications of diabetes develop gradually and can eventually be disabling or even life-threatening."
        },
        "lifestyle_diet_selfcare": {
            "who": "A healthy diet for diabetes includes plenty of fruits, vegetables, whole grains, and lean proteins. Regular physical activity is also important.",
            "cdc": "A healthy eating plan for diabetes includes fruits, vegetables, whole grains, lean proteins, and healthy fats.",
            "nhs": "A healthy diet for diabetes includes eating regular meals, choosing healthier carbohydrates, eating less salt, eating less red and processed meat, and eating more fruit and vegetables."
        }
    },
    
    "hypertension": {
        "definitions_explanations": {
            "who": "Hypertension, or high blood pressure, is a condition in which the blood vessels have persistently raised pressure.",
            "cdc": "High blood pressure, also called hypertension, is blood pressure that is higher than normal.",
            "mayo_clinic": "High blood pressure is a common condition that affects the body's arteries.",
            "nhs": "High blood pressure, or hypertension, rarely has noticeable symptoms but if untreated, increases your risk of serious problems."
        },
        "causes_etiology": {
            "who": "Hypertension can be caused by genetic factors, lifestyle factors such as unhealthy diet, physical inactivity, tobacco and alcohol use, and obesity.",
            "cdc": "High blood pressure usually develops over time and can happen because of unhealthy lifestyle choices, such as not getting enough regular physical activity.",
            "mayo_clinic": "High blood pressure can develop over many years and affects nearly everyone eventually."
        },
        "symptoms": {
            "who": "Hypertension is called a 'silent killer' because it usually has no symptoms.",
            "cdc": "Most people with high blood pressure have no signs or symptoms, even if blood pressure readings reach dangerously high levels.",
            "mayo_clinic": "Most people with high blood pressure have no signs or symptoms, even when blood pressure readings reach dangerously high levels."
        },
        "prevention": {
            "who": "Hypertension can be prevented by reducing salt intake, eating a balanced diet, avoiding harmful use of alcohol, taking regular physical activity, and maintaining a healthy weight.",
            "cdc": "You can prevent high blood pressure by making healthy choices and managing any health conditions you have.",
            "nhs": "High blood pressure can often be prevented or reduced by eating healthily, maintaining a healthy weight, taking regular exercise, drinking alcohol in moderation, and not smoking."
        },
        "treatment_management": {
            "who": "Treatment includes lifestyle modifications and, when necessary, medication to control blood pressure.",
            "cdc": "Treatment for high blood pressure includes lifestyle changes and, if needed, medications.",
            "mayo_clinic": "Treatment for high blood pressure includes lifestyle changes and medications."
        },
        "complications_risks": {
            "who": "Untreated hypertension can lead to heart attack, stroke, kidney failure, and other serious health problems.",
            "cdc": "High blood pressure can cause serious health problems including heart attack, stroke, kidney disease, and vision loss.",
            "mayo_clinic": "High blood pressure can damage your arteries, heart, brain, kidneys, and eyes."
        }
    }
}

def classify_question_type(user_query: str) -> str:
    """Classify the user's question type using NLP patterns"""
    
    query_lower = user_query.lower()
    
    # Question type classification patterns
    if any(word in query_lower for word in ["what is", "define", "explain", "tell me about", "describe"]):
        return "definitions_explanations"
    elif any(word in query_lower for word in ["what causes", "causes", "why", "how does", "what leads to", "reason for"]):
        return "causes_etiology"
    elif any(word in query_lower for word in ["symptoms", "signs", "what are the symptoms", "how do you know", "warning signs"]):
        return "symptoms"
    elif any(word in query_lower for word in ["how can i prevent", "prevent", "avoid", "protection", "prevention", "how to avoid"]):
        return "prevention"
    elif any(word in query_lower for word in ["how is", "treated", "treatment", "manage", "cure", "therapy", "medication"]):
        return "treatment_management"
    elif any(word in query_lower for word in ["what happens if", "complications", "risks", "untreated", "if left untreated", "side effects"]):
        return "complications_risks"
    elif any(word in query_lower for word in ["difference between", "compare", "vs", "versus", "similar to", "unlike"]):
        return "comparisons"
    elif any(word in query_lower for word in ["foods", "diet", "exercise", "lifestyle", "what should i", "recommendations"]):
        return "lifestyle_diet_selfcare"
    else:
        return "definitions_explanations"  # Default fallback

def identify_medical_topic(user_query: str) -> str:
    """Identify the medical topic from the user query"""
    
    query_lower = user_query.lower()
    
    for topic in MEDICAL_KNOWLEDGE_BASE.keys():
        if topic in query_lower:
            return topic
    
    return None

def get_knowledge_sources(question_type: str) -> Dict:
    """Get the appropriate knowledge sources for the question type"""
    
    if question_type in KNOWLEDGE_SOURCE_MAPPING:
        return KNOWLEDGE_SOURCE_MAPPING[question_type]
    
    return KNOWLEDGE_SOURCE_MAPPING["definitions_explanations"]  # Default fallback

def retrieve_medical_data(medical_topic: str, question_type: str) -> Dict:
    """Retrieve medical data from appropriate sources based on question type"""
    
    if medical_topic not in MEDICAL_KNOWLEDGE_BASE:
        return None
    
    topic_data = MEDICAL_KNOWLEDGE_BASE[medical_topic]
    
    if question_type not in topic_data:
        return None
    
    return topic_data[question_type]

def generate_source_aware_response(user_query: str, question_type: str, medical_topic: str, knowledge_sources: Dict, medical_data: Dict) -> str:
    """Generate a response that shows knowledge source matching and retrieval"""
    
    response = f"# **Medical Information Request: {medical_topic.replace('_', ' ').title()}**\n\n"
    
    # 1. Question Classification
    response += "## **🔍 Question Analysis**\n\n"
    response += f"**Question Type**: {question_type.replace('_', ' ').title()}\n"
    response += f"**Medical Topic**: {medical_topic.replace('_', ' ').title()}\n\n"
    
    # 2. Knowledge Source Matching
    response += "## **📊 Knowledge Source Matching**\n\n"
    response += f"**Question Type**: {question_type.replace('_', ' ').title()}\n"
    response += "**Matched Sources**:\n"
    for source in knowledge_sources["sources"]:
        response += f"• {source}\n"
    response += f"\n**Why These Sources**: {knowledge_sources['why']}\n\n"
    
    # 3. Retrieved Medical Data
    if medical_data:
        response += "## **📚 Retrieved Medical Information**\n\n"
        response += "**Data from Trusted Sources**:\n\n"
        
        for source, info in medical_data.items():
            source_name = TRUSTED_MEDICAL_SOURCES[source]["name"]
            reliability = TRUSTED_MEDICAL_SOURCES[source]["reliability"]
            response += f"### **{source_name}** ({reliability})\n"
            response += f"{info}\n\n"
    else:
        response += "## **⚠️ Data Retrieval Notice**\n\n"
        response += "No specific data found for this question type and topic combination.\n\n"
    
    # 4. Source Reliability Information
    response += "## **🏥 Source Reliability Guide**\n\n"
    response += "**Trusted Medical Sources Used**:\n"
    for source_id, source_info in TRUSTED_MEDICAL_SOURCES.items():
        response += f"• **{source_info['name']}** - {source_info['reliability']}\n"
        response += f"  {source_info['description']}\n\n"
    
    # 5. Safety Disclaimer
    response += "## **⚠️ Important Medical Disclaimer**\n\n"
    response += "**This information is compiled from trusted medical sources for educational purposes only.**\n\n"
    response += "• **No diagnosis is provided or implied**\n"
    response += "• **Individual medical care requires professional evaluation**\n"
    response += "• **Consult qualified healthcare providers for medical decisions**\n"
    response += "• **Emergency situations require immediate medical attention**\n\n"
    
    return response

@cl.on_chat_start
async def start():
    """Initialize the knowledge source-aware ChatGPT medical system"""
    
    welcome_message = """# **Knowledge Source-Aware ChatGPT Medical System** 🧠🏥

## **How I Work (Intelligent Source Matching)**

I'm a **ChatGPT-style medical chatbot** that intelligently matches your questions to the right medical knowledge sources:

### **🔍 Question Classification System:**
1. **Definitions/Explanations** → WHO, Mayo Clinic, MedlinePlus
2. **Causes (Etiology)** → CDC/WHO Fact Sheets, Infectious Disease Guidelines
3. **Symptoms** → WHO/CDC Symptom Lists, Public Health Portals
4. **Prevention** → WHO Travel Health, CDC Yellow Book, NHS Guidelines
5. **Treatment/Management** → Clinical Guidelines, Health Education Sites
6. **Complications/Risks** → WHO & CDC Fact Sheets, Medical References
7. **Comparisons** → Health.gov, Mayo Clinic, CDC Comparison Pages
8. **Lifestyle/Diet/Self-Care** → WHO Nutrition, American Heart Association, NHS Diet

### **📊 Knowledge Source Routing:**
- **Question Analysis** → I classify your question type
- **Source Matching** → I find the right medical data sources
- **Data Retrieval** → I get information from WHO, CDC, Mayo Clinic, etc.
- **Source Attribution** → I show you where the information comes from
- **Reliability Guide** → I explain the trustworthiness of each source

### **📚 Available Topics:**
• **Diabetes** - Comprehensive coverage with source matching
• **Hypertension** - Complete information with knowledge source routing

### **💬 How to Use:**
Ask any medical question, and I'll show you:
- How I classified your question
- Which sources I matched it to
- Why those sources are appropriate
- The actual medical information retrieved
- Source reliability and trustworthiness

**Ask your medical question to see my intelligent knowledge source matching in action!**"""
    
    await cl.Message(content=welcome_message).send()

@cl.on_message
async def main(message: cl.Message):
    """Handle medical information requests with knowledge source matching"""
    
    user_query = message.content.strip()
    
    # Step 1: Classify the question type
    question_type = classify_question_type(user_query)
    
    # Step 2: Identify the medical topic
    medical_topic = identify_medical_topic(user_query)
    
    if not medical_topic:
        response = f"# **Medical Information Request**\n\n"
        response += f"I understand you're asking about **{user_query}**, but I need to identify a specific medical topic.\n\n"
        response += "## **Available Topics**\n\n"
        for topic in MEDICAL_KNOWLEDGE_BASE.keys():
            response += f"• **{topic.replace('_', ' ').title()}**\n"
        response += "\n## **How to Ask**\n\n"
        response += "Try: \"What is diabetes?\" or \"What causes hypertension?\"\n\n"
        response += "⚠️ **This information is for educational purposes only.**"
        
        await cl.Message(content=response).send()
        return
    
    # Step 3: Get knowledge sources for the question type
    knowledge_sources = get_knowledge_sources(question_type)
    
    # Step 4: Retrieve medical data from appropriate sources
    medical_data = retrieve_medical_data(medical_topic, question_type)
    
    # Step 5: Generate source-aware response
    response = generate_source_aware_response(
        user_query, question_type, medical_topic, 
        knowledge_sources, medical_data
    )
    
    # Send the intelligent response
    await cl.Message(content=response).send()

if __name__ == "__main__":
    cl.run()
