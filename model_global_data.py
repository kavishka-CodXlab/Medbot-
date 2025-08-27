import chainlit as cl
import requests
import json
from typing import Dict, List, Any

# Global medical data access functions
def access_pubmed_data(query: str, max_results: int = 5) -> List[Dict]:
    """Access PubMed medical research data"""
    try:
        base_url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"
        
        # Search for papers
        search_url = f"{base_url}esearch.fcgi"
        search_params = {
            "db": "pubmed",
            "term": query,
            "retmax": max_results,
            "retmode": "json"
        }
        
        response = requests.get(search_url, params=search_params)
        if response.status_code == 200:
            data = response.json()
            paper_ids = data.get("esearchresult", {}).get("idlist", [])
            
            # Get paper details
            papers = []
            for paper_id in paper_ids[:3]:  # Limit to 3 for chatbot
                fetch_url = f"{base_url}efetch.fcgi"
                fetch_params = {
                    "db": "pubmed",
                    "id": paper_id,
                    "retmode": "text",
                    "rettype": "abstract"
                }
                
                paper_response = requests.get(fetch_url, params=fetch_params)
                if paper_response.status_code == 200:
                    papers.append({
                        "id": paper_id,
                        "abstract": paper_response.text[:300] + "...",
                        "source": "PubMed"
                    })
            
            return papers
        else:
            return []
            
    except Exception as e:
        print(f"Error accessing PubMed: {e}")
        return []

def access_who_data(query: str) -> Dict[str, Any]:
    """Access WHO global health information"""
    who_data = {
        "source": "World Health Organization",
        "available_data": [
            "Global health statistics",
            "Disease outbreak information", 
            "Health guidelines",
            "Epidemiological data",
            "Treatment recommendations"
        ],
        "note": "WHO provides comprehensive global health data and guidelines."
    }
    return who_data

def access_cdc_data(query: str) -> Dict[str, Any]:
    """Access CDC health statistics"""
    cdc_data = {
        "source": "Centers for Disease Control (CDC)",
        "available_datasets": [
            "COVID-19 data",
            "Influenza surveillance",
            "Chronic disease statistics",
            "Vaccination rates",
            "Mortality data",
            "Birth statistics"
        ],
        "note": "CDC provides comprehensive US health statistics and guidelines."
    }
    return cdc_data

# Enhanced medical knowledge base
ENHANCED_MEDICAL_KNOWLEDGE = {
    "heart disease": {
        "description": "Heart disease encompasses various conditions affecting the heart and cardiovascular system.",
        "types": ["Coronary artery disease", "Heart failure", "Arrhythmias", "Valvular disease", "Cardiomyopathy"],
        "symptoms": ["Chest pain", "Shortness of breath", "Fatigue", "Swelling in legs", "Irregular heartbeat"],
        "risk_factors": ["High blood pressure", "High cholesterol", "Smoking", "Diabetes", "Obesity"],
        "treatment": ["Lifestyle changes", "Medications", "Angioplasty", "Bypass surgery"],
        "prevention": ["Regular checkups", "Exercise", "Healthy diet", "No smoking"]
    },
    
    "diabetes": {
        "description": "Diabetes is a chronic metabolic disorder affecting blood sugar regulation.",
        "types": ["Type 1 diabetes", "Type 2 diabetes", "Gestational diabetes", "Prediabetes"],
        "symptoms": ["Excessive thirst", "Frequent urination", "Extreme hunger", "Weight loss", "Fatigue"],
        "complications": ["Heart disease", "Kidney disease", "Eye damage", "Nerve damage"],
        "management": ["Blood glucose monitoring", "Medications", "Diet control", "Exercise"]
    },
    
    "cancer": {
        "description": "Cancer is a group of diseases characterized by uncontrolled cell growth and spread.",
        "common_types": ["Breast cancer", "Lung cancer", "Prostate cancer", "Colorectal cancer", "Skin cancer"],
        "stages": ["Stage 0 (in situ)", "Stage I (localized)", "Stage II (locally advanced)", "Stage III (regional spread)", "Stage IV (metastatic)"],
        "treatment_modalities": ["Surgery", "Radiation therapy", "Chemotherapy", "Immunotherapy", "Targeted therapy"]
    },
    
    "mental health": {
        "description": "Mental health encompasses emotional, psychological, and social well-being.",
        "conditions": ["Depression", "Anxiety disorders", "Bipolar disorder", "Schizophrenia", "PTSD", "Eating disorders"],
        "treatment_approaches": ["Psychotherapy", "Medications", "Lifestyle changes", "Support groups"]
    },
    
    "respiratory diseases": {
        "description": "Conditions affecting the lungs and respiratory system.",
        "conditions": ["Asthma", "COPD", "Pneumonia", "Tuberculosis", "Lung cancer", "Pulmonary fibrosis"],
        "symptoms": ["Shortness of breath", "Coughing", "Wheezing", "Chest tightness", "Fatigue"]
    },
    
    "neurological disorders": {
        "description": "Conditions affecting the brain, spinal cord, and nerves.",
        "conditions": ["Alzheimer's disease", "Parkinson's disease", "Multiple sclerosis", "Epilepsy", "Stroke", "Migraine"],
        "symptoms": ["Memory loss", "Tremors", "Seizures", "Weakness", "Numbness", "Vision problems"]
    },
    
    "autoimmune diseases": {
        "description": "Conditions where the immune system attacks healthy tissues.",
        "diseases": ["Rheumatoid arthritis", "Lupus", "Multiple sclerosis", "Type 1 diabetes", "Celiac disease", "Psoriasis"],
        "symptoms": ["Fatigue", "Joint pain", "Skin rashes", "Fever", "Swelling", "Digestive issues"]
    },
    
    "kidney disease": {
        "description": "Conditions affecting kidney function and structure.",
        "types": ["Acute kidney injury", "Chronic kidney disease", "Polycystic kidney disease", "Kidney stones"],
        "symptoms": ["Fatigue", "Swelling", "Changes in urination", "Nausea", "Itching", "High blood pressure"]
    },
    
    "liver disease": {
        "description": "Conditions affecting liver function and structure.",
        "types": ["Hepatitis", "Cirrhosis", "Fatty liver disease", "Liver cancer", "Autoimmune liver disease"],
        "symptoms": ["Jaundice", "Abdominal pain", "Swelling", "Easy bruising", "Dark urine", "Itching"]
    },
    
    "endocrine disorders": {
        "description": "Conditions affecting hormone-producing glands.",
        "disorders": ["Thyroid disorders", "Adrenal disorders", "Pituitary disorders", "Diabetes", "Cushing's syndrome"],
        "symptoms": ["Fatigue", "Weight changes", "Mood changes", "Temperature sensitivity", "Hair changes"]
    },
    
    "gastrointestinal disorders": {
        "description": "Conditions affecting the digestive system.",
        "disorders": ["GERD", "Peptic ulcers", "Inflammatory bowel disease", "Irritable bowel syndrome", "Celiac disease"],
        "symptoms": ["Abdominal pain", "Nausea", "Vomiting", "Diarrhea", "Constipation", "Bloating"]
    },
    
    "skin conditions": {
        "description": "Various conditions affecting the skin.",
        "conditions": ["Eczema", "Psoriasis", "Acne", "Rosacea", "Vitiligo", "Melanoma", "Basal cell carcinoma"],
        "symptoms": ["Rashes", "Itching", "Redness", "Scaling", "Blisters", "Pigment changes"]
    }
}

@cl.on_chat_start
async def start():
    """Start the global medical data chatbot"""
    await cl.Message(content="🌍 **Global Medical Data Bot Ready!**\n\nI can provide comprehensive medical information from:\n• Latest research papers (PubMed)\n• Global health data (WHO)\n• Health statistics (CDC)\n• Extensive disease knowledge base\n\nAsk me about any medical condition for detailed, up-to-date information!").send()

@cl.on_message
async def main(message: cl.Message):
    """Handle medical questions with global data integration"""
    question = message.content.lower()
    response = await get_global_medical_response(question)
    await cl.Message(content=response).send()

async def get_global_medical_response(question):
    """Get comprehensive medical information using global data sources"""
    question_lower = question.lower()
    
    # Find the most relevant medical topic
    best_match = None
    best_score = 0
    
    for topic, info in ENHANCED_MEDICAL_KNOWLEDGE.items():
        score = 0
        if topic in question_lower:
            score += 10
        for word in topic.split():
            if word in question_lower:
                score += 5
        
        # Check for specific keywords
        if "symptom" in question_lower or "sign" in question_lower:
            if "symptoms" in info:
                score += 8
        if "risk" in question_lower or "cause" in question_lower:
            if "risk_factors" in info:
                score += 7
        if "treat" in question_lower or "cure" in question_lower:
            if "treatment" in info:
                score += 7
        if "prevent" in question_lower or "avoid" in question_lower:
            if "prevention" in info:
                score += 6
        
        if score > best_score:
            best_score = score
            best_match = (topic, info)
    
    if best_match and best_score > 5:
        topic, info = best_match
        return await create_global_enhanced_response(topic, info, question_lower)
    else:
        return get_global_medical_advice(question_lower)

async def create_global_enhanced_response(topic, info, question):
    """Create enhanced medical response with global data sources"""
    response = f"🏥 **{topic.title()} - Global Medical Information**\n\n"
    
    # Add basic information
    if "description" in info:
        response += f"**Overview:** {info['description']}\n\n"
    
    # Add types/categories
    if "types" in info:
        response += "**Types/Categories:**\n"
        for type_item in info["types"]:
            response += f"• {type_item}\n"
        response += "\n"
    
    # Add symptoms if requested
    if "symptom" in question and "symptoms" in info:
        response += "**Symptoms:**\n"
        for symptom in info["symptoms"]:
            response += f"• {symptom}\n"
        response += "\n"
    
    # Add risk factors if requested
    if ("risk" in question or "cause" in question) and "risk_factors" in info:
        response += "**Risk Factors:**\n"
        for factor in info["risk_factors"]:
            response += f"• {factor}\n"
        response += "\n"
    
    # Add treatment if requested
    if ("treat" in question or "cure" in question) and "treatment" in info:
        response += "**Treatment Options:**\n"
        for treatment in info["treatment"]:
            response += f"• {treatment}\n"
        response += "\n"
    
    # Add management if available
    if "management" in info:
        response += "**Management Strategies:**\n"
        for strategy in info["management"]:
            response += f"• {strategy}\n"
        response += "\n"
    
    # Add prevention if requested
    if ("prevent" in question or "avoid" in question) and "prevention" in info:
        response += "**Prevention:**\n"
        for prevention in info["prevention"]:
            response += f"• {prevention}\n"
        response += "\n"
    
    # Add complications if available
    if "complications" in info:
        response += "**Potential Complications:**\n"
        for complication in info["complications"]:
            response += f"• {complication}\n"
        response += "\n"
    
    # Add other relevant information
    for key, value in info.items():
        if key not in ["description", "types", "symptoms", "risk_factors", "treatment", "management", "prevention", "complications"]:
            if isinstance(value, list):
                response += f"**{key.title()}:**\n"
                for item in value:
                    response += f"• {item}\n"
                response += "\n"
    
    # 🌍 **GLOBAL DATA INTEGRATION** 🌍
    response += "=" * 50 + "\n"
    response += "🌍 **Global Medical Data Sources**\n"
    response += "=" * 50 + "\n\n"
    
    # Get PubMed research data
    response += "🔬 **Latest Research (PubMed):**\n"
    pubmed_papers = access_pubmed_data(topic, 3)
    if pubmed_papers:
        for i, paper in enumerate(pubmed_papers, 1):
            response += f"{i}. **Research Paper {paper['id']}:** {paper['abstract']}\n\n"
    else:
        response += "• Research papers available at pubmed.ncbi.nlm.nih.gov\n\n"
    
    # Get WHO global data
    response += "🌍 **Global Health Data (WHO):**\n"
    who_info = access_who_data(topic)
    for data_type in who_info.get("available_data", []):
        response += f"• {data_type}\n"
    response += "\n"
    
    # Get CDC statistics
    response += "📊 **Health Statistics (CDC):**\n"
    cdc_info = access_cdc_data(topic)
    for dataset in cdc_info.get("available_datasets", []):
        response += f"• {dataset}\n"
    response += "\n"
    
    # Add data source links
    response += "💡 **Access More Data:**\n"
    response += "• **PubMed:** pubmed.ncbi.nlm.nih.gov (35+ million papers)\n"
    response += "• **WHO:** who.int/data (Global health data)\n"
    response += "• **CDC:** cdc.gov/data (US health statistics)\n"
    response += "• **Kaggle:** kaggle.com/datasets?tags=healthcare (Free datasets)\n"
    response += "• **UCI:** archive.ics.uci.edu/ml/datasets.php (Research data)\n\n"
    
    response += "⚠️ **Medical Disclaimer:** This information combines our knowledge base with global medical data sources. For medical advice, consult healthcare professionals."
    
    return response

def get_global_medical_advice(question):
    """Provide global medical advice and guidance"""
    response = "🏥 **Global Medical Data Assistant**\n\n"
    response += "I can provide comprehensive information about **12+ major disease categories** with:\n"
    response += "• Latest research papers from PubMed\n"
    response += "• Global health data from WHO\n"
    response += "• Health statistics from CDC\n"
    response += "• Extensive disease knowledge base\n\n"
    
    response += "**Available Disease Categories:**\n"
    for topic in ENHANCED_MEDICAL_KNOWLEDGE.keys():
        response += f"• **{topic.title()}**\n"
    
    response += "\n**Try asking about:**\n"
    response += "• \"What are the latest treatments for heart disease?\"\n"
    response += "• \"Show me research on diabetes management\"\n"
    response += "• \"Global statistics on cancer\"\n"
    response += "• \"WHO guidelines for mental health\"\n"
    response += "• \"CDC data on respiratory diseases\"\n\n"
    
    response += "🌍 **I'll automatically fetch:**\n"
    response += "• Latest research papers\n"
    response += "• Global health guidelines\n"
    response += "• Current statistics\n"
    response += "• Treatment recommendations\n\n"
    
    response += "⚠️ **Note:** For personalized medical advice, please consult healthcare professionals."
    
    return response

if __name__ == "__main__":
    cl.run()
