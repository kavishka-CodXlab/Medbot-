import chainlit as cl

# Enhanced medical knowledge with many more diseases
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
    """Start the enhanced medical chatbot"""
    await cl.Message(content="✅ Enhanced Medical Bot Ready! I can provide comprehensive information about 12+ major disease categories.").send()

@cl.on_message
async def main(message: cl.Message):
    """Handle medical questions with comprehensive responses"""
    question = message.content.lower()
    response = await get_enhanced_response(question)
    await cl.Message(content=response).send()

async def get_enhanced_response(question):
    """Get enhanced medical information from knowledge base"""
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
        return format_enhanced_response(topic, info, question_lower)
    else:
        return get_enhanced_medical_advice(question_lower)

def format_enhanced_response(topic, info, question):
    """Format enhanced medical information"""
    response = f"🏥 **{topic.title()} - Comprehensive Information**\n\n"
    
    # Add description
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
    
    response += "⚠️ **Medical Disclaimer:** This information is for educational purposes only. Always consult healthcare professionals for medical advice, diagnosis, and treatment."
    
    return response

def get_enhanced_medical_advice(question):
    """Provide enhanced medical advice and guidance"""
    response = "🏥 **Enhanced Medical Information Assistant**\n\n"
    response += "I can provide comprehensive information about **12+ major disease categories** including:\n\n"
    
    # List all available topics
    for topic in ENHANCED_MEDICAL_KNOWLEDGE.keys():
        response += f"• **{topic.title()}**\n"
    
    response += "\n**Try asking about:**\n"
    response += "• Heart disease symptoms and treatment\n"
    response += "• Diabetes management and complications\n"
    response += "• Cancer types and prevention\n"
    response += "• Mental health conditions and therapy\n"
    response += "• Respiratory diseases and diagnosis\n"
    response += "• Neurological disorders and symptoms\n"
    response += "• Autoimmune diseases and treatment\n"
    response += "• Kidney and liver diseases\n"
    response += "• Endocrine and gastrointestinal disorders\n"
    response += "• Skin conditions\n\n"
    
    response += "**For specific information, ask:**\n"
    response += "• \"What are the symptoms of heart disease?\"\n"
    response += "• \"How to prevent diabetes?\"\n"
    response += "• \"Cancer treatment options\"\n"
    response += "• \"Mental health therapy approaches\"\n"
    response += "• \"Kidney disease symptoms\"\n"
    response += "• \"Autoimmune disease treatment\"\n\n"
    
    response += "⚠️ **Note:** For personalized medical advice, please consult healthcare professionals."
    
    return response

if __name__ == "__main__":
    cl.run()
