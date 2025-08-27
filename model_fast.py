import chainlit as cl

# Pre-defined medical knowledge for instant responses
MEDICAL_KNOWLEDGE = {
    "heart disease": {
        "description": "Heart disease refers to various conditions affecting the heart and blood vessels.",
        "types": ["Coronary artery disease", "Heart failure", "Arrhythmias", "Valve problems"],
        "symptoms": ["Chest pain", "Shortness of breath", "Fatigue", "Swelling in legs", "Irregular heartbeat"],
        "risk_factors": ["High blood pressure", "High cholesterol", "Smoking", "Diabetes", "Obesity", "Family history"],
        "prevention": ["Regular exercise", "Healthy diet", "No smoking", "Manage stress", "Regular checkups"]
    },
    "diabetes": {
        "description": "Diabetes is a chronic condition where the body cannot properly regulate blood sugar levels.",
        "types": ["Type 1 diabetes", "Type 2 diabetes", "Gestational diabetes"],
        "symptoms": ["Increased thirst", "Frequent urination", "Hunger", "Fatigue", "Blurred vision", "Slow healing"],
        "risk_factors": ["Family history", "Obesity", "Physical inactivity", "Age", "Poor diet"],
        "management": ["Blood sugar monitoring", "Medication", "Diet control", "Exercise", "Regular checkups"]
    },
    "hypertension": {
        "description": "Hypertension (high blood pressure) is consistently elevated blood pressure.",
        "symptoms": ["Often no symptoms", "Headaches", "Dizziness", "Nosebleeds", "Chest pain"],
        "risk_factors": ["Age", "Family history", "Obesity", "Lack of exercise", "High salt diet", "Stress"],
        "complications": ["Heart disease", "Stroke", "Kidney disease", "Eye problems"],
        "treatment": ["Lifestyle changes", "Medication", "Regular monitoring", "Diet modification"]
    },
    "cancer": {
        "description": "Cancer is a group of diseases characterized by uncontrolled cell growth.",
        "common_types": ["Breast cancer", "Lung cancer", "Prostate cancer", "Colon cancer", "Skin cancer"],
        "symptoms": ["Unexplained weight loss", "Fatigue", "Pain", "Skin changes", "Lumps", "Changes in bowel habits"],
        "risk_factors": ["Age", "Family history", "Tobacco use", "Poor diet", "Lack of exercise", "Sun exposure"],
        "prevention": ["No smoking", "Healthy diet", "Regular exercise", "Sun protection", "Regular screenings"]
    },
    "mental health": {
        "description": "Mental health includes emotional, psychological, and social well-being.",
        "conditions": ["Depression", "Anxiety", "Bipolar disorder", "Schizophrenia", "PTSD"],
        "symptoms": ["Mood changes", "Anxiety", "Depression", "Sleep problems", "Appetite changes", "Social withdrawal"],
        "risk_factors": ["Family history", "Trauma", "Stress", "Substance abuse", "Medical conditions"],
        "treatment": ["Therapy", "Medication", "Lifestyle changes", "Support groups", "Professional help"]
    }
}

@cl.on_chat_start
async def start():
    """Start the medical chatbot instantly"""
    await cl.Message(content="✅ Medical Bot Ready! Ask me about any medical topic.").send()

@cl.on_message
async def main(message: cl.Message):
    """Handle medical questions with instant responses"""
    question = message.content.lower()
    
    # Find relevant medical topic
    response = "I'm your medical information assistant. I can provide information about:\n"
    response += "• Heart disease\n• Diabetes\n• Hypertension\n• Cancer\n• Mental health\n\n"
    
    # Check if question matches any medical topic
    for topic, info in MEDICAL_KNOWLEDGE.items():
        if topic in question or any(word in question for word in topic.split()):
            response = f"📚 **{topic.title()}**\n\n"
            response += f"**Description:** {info['description']}\n\n"
            
            # Add relevant information based on question keywords
            if "symptom" in question or "sign" in question:
                if "symptoms" in info:
                    response += f"**Symptoms:** {', '.join(info['symptoms'])}\n\n"
            
            if "risk" in question or "cause" in question:
                if "risk_factors" in info:
                    response += f"**Risk Factors:** {', '.join(info['risk_factors'])}\n\n"
            
            if "prevent" in question or "avoid" in question:
                if "prevention" in info:
                    response += f"**Prevention:** {', '.join(info['prevention'])}\n\n"
            
            if "treat" in question or "manage" in question:
                if "treatment" in info:
                    response += f"**Treatment:** {', '.join(info['treatment'])}\n\n"
                elif "management" in info:
                    response += f"**Management:** {', '.join(info['management'])}\n\n"
            
            # Add general information
            for key, value in info.items():
                if key not in ["description", "symptoms", "risk_factors", "prevention", "treatment", "management"]:
                    if isinstance(value, list):
                        response += f"**{key.title()}:** {', '.join(value)}\n\n"
                    else:
                        response += f"**{key.title()}:** {value}\n\n"
            
            response += "⚠️ **Disclaimer:** This is general information only. For medical advice, please consult a healthcare professional."
            break
    else:
        # General medical advice
        response += "**For your specific question:**\n"
        response += "I can provide general information about common medical topics. "
        response += "For personalized medical advice, please consult a healthcare professional.\n\n"
        response += "**Try asking about:**\n"
        response += "• Heart disease symptoms\n• Diabetes management\n• High blood pressure prevention\n• Cancer risk factors\n• Mental health support"
    
    await cl.Message(content=response).send()

if __name__ == "__main__":
    cl.run()
