import chainlit as cl
import asyncio
from typing import Dict, List, Optional, Tuple

# ChatGPT-style medical knowledge base with trusted sources
CHATGPT_MEDICAL_KB = {
    "diabetes": {
        "introduction": "Diabetes is a long-term condition that affects how your body processes blood sugar (glucose).",
        "core_information": {
            "definition": "A chronic metabolic disorder where the body cannot properly regulate blood sugar levels due to insulin problems.",
            "causes": [
                "Type 1: Autoimmune destruction of insulin-producing cells",
                "Type 2: Insulin resistance and reduced insulin production",
                "Gestational: Hormonal changes during pregnancy"
            ],
            "symptoms": [
                "Frequent urination (polyuria)",
                "Excessive thirst (polydipsia)",
                "Increased hunger despite eating",
                "Unexplained weight loss",
                "Fatigue and weakness",
                "Blurred vision",
                "Slow-healing cuts or bruises"
            ],
            "risk_factors": [
                "Family history of diabetes",
                "Being overweight or obese",
                "Physical inactivity",
                "Poor diet high in processed foods",
                "Age (risk increases with age)",
                "Ethnic background (higher risk in certain groups)"
            ],
            "prevention": [
                "Maintain healthy weight through diet and exercise",
                "Regular physical activity (150 minutes per week)",
                "Balanced diet rich in fruits, vegetables, and whole grains",
                "Limit processed foods and added sugars",
                "Regular health check-ups"
            ],
            "treatment_management": [
                "Blood glucose monitoring",
                "Medication adherence (insulin or oral medications)",
                "Regular medical appointments",
                "Foot and eye examinations",
                "Lifestyle modifications"
            ],
            "complications": [
                "Heart disease and stroke",
                "Kidney disease (nephropathy)",
                "Eye problems (retinopathy)",
                "Nerve damage (neuropathy)",
                "Foot problems and infections"
            ]
        },
        "safety_disclaimer": "This information is for general educational purposes only. Please consult a healthcare professional for personalized medical advice and treatment planning."
    },
    
    "hypertension": {
        "introduction": "Hypertension, or high blood pressure, is a condition where blood pressure is consistently elevated above normal levels.",
        "core_information": {
            "definition": "A condition where the force of blood against artery walls is too high, often called the 'silent killer' due to lack of symptoms.",
            "causes": [
                "High sodium intake",
                "Lack of physical activity",
                "Obesity and metabolic syndrome",
                "Excessive alcohol consumption",
                "Chronic stress",
                "Family history and genetics"
            ],
            "symptoms": [
                "Usually no symptoms (silent condition)",
                "Severe cases may cause headaches",
                "Shortness of breath",
                "Nosebleeds",
                "Chest pain"
            ],
            "risk_factors": [
                "Age (risk increases with age)",
                "Family history",
                "Being overweight or obese",
                "Physical inactivity",
                "High salt diet",
                "Excessive alcohol use"
            ],
            "prevention": [
                "Reduce sodium intake (less than 2,300mg daily)",
                "DASH diet (fruits, vegetables, low-fat dairy)",
                "Regular aerobic exercise (150 minutes per week)",
                "Maintain healthy weight",
                "Limit alcohol and quit smoking",
                "Stress management techniques"
            ],
            "treatment_management": [
                "Lifestyle modifications as first line",
                "Medications: ACE inhibitors, ARBs, calcium channel blockers",
                "Regular blood pressure monitoring",
                "Regular medical follow-up"
            ],
            "complications": [
                "Heart disease and heart attack",
                "Stroke and cerebrovascular disease",
                "Kidney disease and failure",
                "Vision problems and retinopathy",
                "Cognitive decline and dementia"
            ]
        },
        "safety_disclaimer": "This is general medical information. For testing, treatment, or management, please consult a doctor."
    },
    
    "heart_disease": {
        "introduction": "Heart disease, also called cardiovascular disease, refers to various conditions affecting the heart and blood vessels.",
        "core_information": {
            "definition": "A group of conditions that affect the heart and blood vessels, representing the leading cause of death globally.",
            "causes": [
                "Coronary artery disease (narrowed arteries)",
                "High blood pressure",
                "High cholesterol levels",
                "Smoking and tobacco use",
                "Diabetes and obesity",
                "Physical inactivity"
            ],
            "symptoms": [
                "Chest pain or discomfort (angina)",
                "Shortness of breath",
                "Fatigue and weakness",
                "Swelling in legs, ankles, or feet",
                "Irregular heartbeat",
                "Pain radiating to arm, jaw, or back"
            ],
            "risk_factors": [
                "High blood pressure",
                "High cholesterol levels",
                "Smoking and tobacco use",
                "Diabetes and obesity",
                "Physical inactivity",
                "Unhealthy diet",
                "Excessive alcohol consumption"
            ],
            "prevention": [
                "Regular cardiovascular exercise",
                "Heart-healthy diet (Mediterranean or DASH)",
                "Smoking cessation",
                "Blood pressure and cholesterol management",
                "Stress management",
                "Regular health screenings"
            ],
            "treatment_management": [
                "Lifestyle modifications",
                "Medications for blood pressure and cholesterol",
                "Surgical procedures when necessary",
                "Cardiac rehabilitation programs",
                "Regular medical monitoring"
            ],
            "complications": [
                "Heart attack",
                "Heart failure",
                "Stroke",
                "Arrhythmia",
                "Sudden cardiac arrest"
            ]
        },
        "safety_disclaimer": "This is general medical information. For testing, diagnosis, or treatment, please consult a doctor."
    },
    
    "cancer": {
        "introduction": "Cancer is a group of diseases characterized by uncontrolled cell growth that can invade and destroy normal body tissue.",
        "core_information": {
            "definition": "A disease where abnormal cells divide uncontrollably and can spread to other parts of the body.",
            "causes": [
                "Tobacco use and secondhand smoke",
                "Excessive ultraviolet radiation exposure",
                "Unhealthy diet and physical inactivity",
                "Obesity and excessive alcohol consumption",
                "Family history and genetic factors",
                "Certain infections (HPV, HBV, H. pylori)"
            ],
            "symptoms": [
                "Unexplained weight loss",
                "Fatigue and weakness",
                "Persistent pain",
                "Changes in skin appearance",
                "Unusual bleeding or discharge",
                "Changes in bowel or bladder habits"
            ],
            "risk_factors": [
                "Age (risk increases with age)",
                "Family history of cancer",
                "Tobacco use",
                "Excessive sun exposure",
                "Poor diet and physical inactivity",
                "Excessive alcohol consumption"
            ],
            "prevention": [
                "Avoid tobacco products and secondhand smoke",
                "Protect skin from UV radiation",
                "Maintain healthy weight through diet and exercise",
                "Limit alcohol consumption",
                "Get vaccinated against cancer-causing viruses",
                "Regular cancer screenings"
            ],
            "treatment_management": [
                "Surgery - removal of cancerous tissue",
                "Radiation therapy - targeted radiation treatment",
                "Chemotherapy - systemic drug treatment",
                "Immunotherapy - boosting immune system response",
                "Targeted therapy - drugs targeting specific cancer features"
            ],
            "complications": [
                "Metastasis (spread to other organs)",
                "Treatment side effects",
                "Emotional and psychological impact",
                "Financial burden",
                "Impact on daily life and relationships"
            ]
        },
        "safety_disclaimer": "This is general medical information. For testing, diagnosis, or treatment, please consult a doctor."
    },
    
    "mental_health": {
        "introduction": "Mental health encompasses emotional, psychological, and social well-being, affecting how we think, feel, and act in daily life.",
        "core_information": {
            "definition": "A state of well-being where individuals can realize their potential, cope with normal stresses, and contribute to their community.",
            "causes": [
                "Biological factors (genetics, brain chemistry)",
                "Life experiences (trauma, abuse)",
                "Family history of mental health conditions",
                "Chronic stress or medical conditions",
                "Substance use and abuse",
                "Social isolation and loneliness"
            ],
            "symptoms": [
                "Persistent sadness or low mood",
                "Excessive worry or anxiety",
                "Changes in sleep patterns",
                "Changes in appetite or weight",
                "Loss of interest in activities",
                "Difficulty concentrating",
                "Thoughts of self-harm or suicide"
            ],
            "risk_factors": [
                "Family history of mental health conditions",
                "Traumatic life experiences",
                "Chronic stress or medical conditions",
                "Substance use and abuse",
                "Social isolation and loneliness",
                "Financial difficulties"
            ],
            "prevention": [
                "Maintain regular sleep schedule",
                "Exercise regularly and stay physically active",
                "Practice stress management techniques",
                "Stay connected with friends and family",
                "Seek professional help when needed",
                "Maintain a balanced lifestyle"
            ],
            "treatment_management": [
                "Psychotherapy (talk therapy)",
                "Medication when appropriate",
                "Lifestyle modifications",
                "Support groups",
                "Regular medical monitoring",
                "Crisis intervention when needed"
            ],
            "complications": [
                "Difficulty functioning in daily life",
                "Relationship problems",
                "Work or school performance issues",
                "Substance abuse",
                "Self-harm or suicidal thoughts",
                "Physical health problems"
            ]
        },
        "safety_disclaimer": "This is general medical information. For testing, diagnosis, or treatment, please consult a mental health professional."
    }
}

def create_chatgpt_style_response(user_query: str) -> str:
    """Create a ChatGPT-style medical response following the exact 4-part framework"""
    
    query_lower = user_query.lower()
    
    # Find matching medical topic
    matched_topic = None
    for topic in CHATGPT_MEDICAL_KB.keys():
        if topic in query_lower or any(word in query_lower for word in topic.split('_')):
            matched_topic = topic
            break
    
    if matched_topic:
        info = CHATGPT_MEDICAL_KB[matched_topic]
        
        # ChatGPT-style response structure following the 4-part framework
        response = f"# **{matched_topic.replace('_', ' ').title()}**\n\n"
        
        # 1. ACKNOWLEDGE / INTRODUCTION
        response += f"## **Introduction**\n{info['introduction']}\n\n"
        
        # 2. CORE MEDICAL INFORMATION
        response += "## **Core Medical Information**\n\n"
        
        core_info = info['core_information']
        
        # Definition
        if 'definition' in core_info:
            response += f"### **Definition**\n{core_info['definition']}\n\n"
        
        # Causes
        if 'causes' in core_info:
            response += "### **Causes**\n"
            for cause in core_info['causes']:
                response += f"• {cause}\n"
            response += "\n"
        
        # Symptoms
        if 'symptoms' in core_info:
            response += "### **Symptoms**\n"
            for symptom in core_info['symptoms']:
                response += f"• {symptom}\n"
            response += "\n"
        
        # Risk Factors
        if 'risk_factors' in core_info:
            response += "### **Risk Factors**\n"
            for risk in core_info['risk_factors']:
                response += f"• {risk}\n"
            response += "\n"
        
        # Prevention
        if 'prevention' in core_info:
            response += "### **Prevention**\n"
            for prevention in core_info['prevention']:
                response += f"• {prevention}\n"
            response += "\n"
        
        # Treatment/Management
        if 'treatment_management' in core_info:
            response += "### **Treatment / Management**\n"
            for treatment in core_info['treatment_management']:
                response += f"• {treatment}\n"
            response += "\n"
        
        # Complications
        if 'complications' in core_info:
            response += "### **Complications**\n"
            for complication in core_info['complications']:
                response += f"• {complication}\n"
            response += "\n"
        
        # 3. CLARITY / SIMPLICITY (built into the structure above)
        
        # 4. SAFETY DISCLAIMER
        response += "## **Safety Disclaimer**\n\n"
        response += f"⚠️ **{info['safety_disclaimer']}**\n\n"
        
        return response
    
    else:
        # ChatGPT-style response for unknown topics
        available_topics = list(CHATGPT_MEDICAL_KB.keys())
        available_topics_formatted = [topic.replace('_', ' ').title() for topic in available_topics]
        
        response = f"# **Medical Information Request**\n\n"
        response += f"I understand you're asking about **{user_query}**, but I don't have comprehensive information about this specific topic in my current medical knowledge base.\n\n"
        
        response += "## **Available Medical Topics**\n\n"
        for topic in available_topics_formatted:
            response += f"• **{topic}**\n"
        response += "\n"
        
        response += "## **How to Get Help**\n\n"
        response += "• **Ask about one of the topics above** for detailed, structured information\n"
        response += "• **Consult your healthcare provider** for specific medical advice\n"
        response += "• **Use emergency services** for urgent medical situations\n\n"
        
        response += "## **Important Note**\n\n"
        response += "⚠️ **This information is for general educational purposes only and does not constitute medical advice.**\n\n"
        
        return response

@cl.on_chat_start
async def start():
    """Initialize the ChatGPT-style medical information system"""
    
    welcome_message = """# **ChatGPT-Style Medical Information System** 🏥

## **How I Work (Following the Exact ChatGPT Framework)**

I'm designed to provide **safe, structured medical information** using the exact 4-part response framework:

### **✅ My 4-Part Response Structure:**
1. **Acknowledge / Introduction** - Brief, neutral introduction to the condition
2. **Core Medical Information** - Organized into clear sections (Definition, Causes, Symptoms, etc.)
3. **Clarity / Simplicity** - Bullet points and simple language throughout
4. **Safety Disclaimer** - Gentle reminder to seek professional care

### **📚 Available Topics:**
• **Diabetes** - Types, symptoms, and management
• **Hypertension** - Blood pressure categories and prevention
• **Heart Disease** - Types, risk factors, and emergency signs
• **Cancer** - Prevention, early detection, and treatment options
• **Mental Health** - Common conditions and when to seek help

### **💬 How to Use:**
Simply ask about any medical topic, and I'll provide a **ChatGPT-style structured response** with:
- Clear introduction
- Organized core information
- Simple, bullet-point format
- Safety disclaimers

**Ask your medical question to see the exact ChatGPT response framework in action!**"""
    
    await cl.Message(content=welcome_message).send()

@cl.on_message
async def main(message: cl.Message):
    """Handle medical information requests with ChatGPT-style structured responses"""
    
    user_query = message.content.strip()
    
    # Create ChatGPT-style response
    response = create_chatgpt_style_response(user_query)
    
    # Send the structured response
    await cl.Message(content=response).send()

if __name__ == "__main__":
    cl.run()
