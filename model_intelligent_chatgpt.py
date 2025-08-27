import chainlit as cl
import asyncio
import re
from typing import Dict, List, Optional, Tuple
from dataclasses import dataclass

# Question classification patterns and keywords
QUESTION_CLASSIFICATION = {
    "definition_explanation": {
        "keywords": ["what is", "what are", "define", "explain", "tell me about", "describe"],
        "examples": ["What is diabetes?", "Tell me about hypertension", "Define cancer"]
    },
    "causes": {
        "keywords": ["what causes", "causes", "why", "how does", "what leads to", "reason for"],
        "examples": ["What causes hepatitis B?", "Why do people get diabetes?", "What leads to heart disease?"]
    },
    "symptoms": {
        "keywords": ["symptoms", "signs", "what are the symptoms", "how do you know", "warning signs"],
        "examples": ["What are the symptoms of malaria?", "How do you know if you have diabetes?", "Warning signs of cancer"]
    },
    "prevention": {
        "keywords": ["how can i prevent", "prevent", "avoid", "protection", "prevention", "how to avoid"],
        "examples": ["How can I prevent dengue fever?", "How to avoid heart disease?", "Prevention of diabetes"]
    },
    "treatment_management": {
        "keywords": ["how is", "treated", "treatment", "manage", "cure", "therapy", "medication"],
        "examples": ["How is asthma treated?", "Treatment for diabetes", "How to manage hypertension"]
    },
    "complications_risks": {
        "keywords": ["what happens if", "complications", "risks", "untreated", "if left untreated", "side effects"],
        "examples": ["What happens if hypertension is untreated?", "Complications of diabetes", "Risks of untreated cancer"]
    },
    "comparison": {
        "keywords": ["difference between", "compare", "vs", "versus", "similar to", "unlike"],
        "examples": ["What is the difference between flu and cold?", "Compare Type 1 and Type 2 diabetes"]
    },
    "lifestyle_advice": {
        "keywords": ["foods", "diet", "exercise", "lifestyle", "what should i", "recommendations"],
        "examples": ["What foods should I eat for high cholesterol?", "Lifestyle changes for diabetes", "Exercise recommendations"]
    }
}

# Intelligent medical knowledge base organized by question types
INTELLIGENT_MEDICAL_KB = {
    "diabetes": {
        "definition_explanation": {
            "intro": "Diabetes is a chronic metabolic disorder where the body cannot properly regulate blood sugar (glucose) levels.",
            "core_info": "The condition occurs when either the pancreas doesn't produce enough insulin (Type 1) or the body becomes resistant to insulin (Type 2). Insulin is a hormone that helps glucose enter cells to be used for energy.",
            "key_points": [
                "Chronic condition affecting blood sugar regulation",
                "Two main types: Type 1 and Type 2",
                "Affects how the body processes glucose",
                "Requires ongoing management and monitoring"
            ]
        },
        "causes": {
            "intro": "Diabetes develops due to various factors affecting insulin production or effectiveness.",
            "core_info": "The exact cause depends on the type of diabetes, but involves problems with insulin - either the body doesn't make enough or can't use it effectively.",
            "key_points": [
                "Type 1: Autoimmune destruction of insulin-producing cells",
                "Type 2: Insulin resistance and reduced insulin production",
                "Gestational: Hormonal changes during pregnancy",
                "Risk factors: genetics, lifestyle, obesity, age"
            ]
        },
        "symptoms": {
            "intro": "Diabetes symptoms can develop gradually and vary in severity between individuals.",
            "core_info": "Common symptoms include increased thirst, frequent urination, and unexplained weight loss. Some people may not notice symptoms in early stages.",
            "key_points": [
                "Frequent urination (polyuria)",
                "Excessive thirst (polydipsia)",
                "Increased hunger despite eating",
                "Unexplained weight loss",
                "Fatigue and weakness",
                "Blurred vision",
                "Slow-healing cuts or bruises"
            ],
            "variation_note": "Symptoms can vary in severity and may develop gradually. Some people may not notice symptoms in early stages."
        },
        "prevention": {
            "intro": "While Type 1 diabetes cannot be prevented, Type 2 diabetes can often be prevented or delayed through lifestyle changes.",
            "core_info": "Prevention focuses on maintaining a healthy weight, regular physical activity, and a balanced diet.",
            "key_points": [
                "Maintain healthy weight through diet and exercise",
                "Regular physical activity (150 minutes per week)",
                "Balanced diet rich in fruits, vegetables, and whole grains",
                "Limit processed foods and added sugars",
                "Regular health check-ups and screenings",
                "Avoid smoking and excessive alcohol consumption"
            ]
        },
        "treatment_management": {
            "intro": "Diabetes treatment involves a combination of lifestyle modifications, medication, and regular monitoring.",
            "core_info": "Treatment is personalized and focuses on maintaining blood sugar levels within target ranges to prevent complications.",
            "key_points": [
                "Blood glucose monitoring and tracking",
                "Medication adherence (insulin or oral medications)",
                "Regular medical appointments and check-ups",
                "Foot and eye examinations",
                "Lifestyle modifications (diet and exercise)",
                "Education and self-management support"
            ],
            "note": "Treatment plans are personalized and should be developed with healthcare providers."
        },
        "complications_risks": {
            "intro": "Untreated or poorly managed diabetes can lead to serious complications affecting multiple organ systems.",
            "core_info": "Long-term high blood sugar levels can damage blood vessels and nerves throughout the body.",
            "key_points": [
                "Heart disease and stroke (cardiovascular complications)",
                "Kidney disease (nephropathy) and kidney failure",
                "Eye problems (retinopathy) and vision loss",
                "Nerve damage (neuropathy) affecting hands and feet",
                "Foot problems and infections",
                "Skin conditions and slow wound healing"
            ],
            "warning": "These complications can be prevented or delayed with proper diabetes management and regular medical care."
        },
        "lifestyle_advice": {
            "intro": "Lifestyle modifications are crucial for diabetes management and can significantly improve outcomes.",
            "core_info": "A healthy lifestyle helps control blood sugar levels and reduces the risk of complications.",
            "key_points": [
                "Follow a balanced meal plan with regular timing",
                "Choose complex carbohydrates over simple sugars",
                "Include lean proteins and healthy fats",
                "Regular physical activity (both aerobic and strength training)",
                "Stress management techniques",
                "Adequate sleep and rest",
                "Regular blood sugar monitoring"
            ]
        }
    },
    
    "hypertension": {
        "definition_explanation": {
            "intro": "Hypertension, or high blood pressure, is a condition where blood pressure is consistently elevated above normal levels.",
            "core_info": "It's often called the 'silent killer' because it typically has no symptoms but can cause serious health problems.",
            "key_points": [
                "Consistently elevated blood pressure",
                "Normal: less than 120/80 mmHg",
                "Stage 1: 130-139/80-89 mmHg",
                "Stage 2: 140/90 mmHg or higher",
                "Crisis: 180/120 mmHg or higher"
            ]
        },
        "causes": {
            "intro": "Hypertension can develop from various factors, often related to lifestyle choices and genetics.",
            "core_info": "While the exact cause isn't always clear, several factors contribute to high blood pressure.",
            "key_points": [
                "High sodium intake and poor diet",
                "Lack of physical activity and obesity",
                "Excessive alcohol consumption",
                "Chronic stress and poor sleep",
                "Family history and genetics",
                "Age (risk increases with age)"
            ]
        },
        "symptoms": {
            "intro": "Hypertension is often asymptomatic, which is why regular blood pressure monitoring is important.",
            "core_info": "Most people with high blood pressure don't experience symptoms until it becomes severe.",
            "key_points": [
                "Usually no symptoms (silent condition)",
                "Severe cases may cause headaches",
                "Shortness of breath and chest pain",
                "Vision problems and dizziness",
                "Irregular heartbeat"
            ],
            "variation_note": "Symptoms vary greatly between individuals. Many people have no symptoms despite having dangerously high blood pressure."
        },
        "prevention": {
            "intro": "Hypertension can often be prevented through healthy lifestyle choices and regular monitoring.",
            "core_info": "Prevention focuses on maintaining a healthy weight, reducing salt intake, and staying physically active.",
            "key_points": [
                "Reduce sodium intake (less than 2,300mg daily)",
                "DASH diet (fruits, vegetables, low-fat dairy)",
                "Regular aerobic exercise (150 minutes per week)",
                "Maintain healthy weight",
                "Limit alcohol and quit smoking",
                "Stress management techniques",
                "Regular blood pressure monitoring"
            ]
        },
        "treatment_management": {
            "intro": "Hypertension treatment involves lifestyle modifications and, when necessary, medication.",
            "core_info": "Treatment is personalized and focuses on achieving and maintaining target blood pressure levels.",
            "key_points": [
                "Lifestyle modifications as first line treatment",
                "Medications: ACE inhibitors, ARBs, calcium channel blockers",
                "Regular blood pressure monitoring and tracking",
                "Regular medical follow-up and adjustments",
                "Patient education and self-management support"
            ],
            "note": "Treatment plans are individualized and should be developed with healthcare providers."
        },
        "complications_risks": {
            "intro": "Untreated hypertension can lead to serious complications affecting the heart, brain, kidneys, and eyes.",
            "core_info": "Long-term high blood pressure damages blood vessels and organs throughout the body.",
            "key_points": [
                "Heart disease and heart attack",
                "Stroke and cerebrovascular disease",
                "Kidney disease and kidney failure",
                "Vision problems and retinopathy",
                "Cognitive decline and dementia",
                "Aneurysm and blood vessel damage"
            ],
            "warning": "These complications can be prevented with proper blood pressure management and regular medical care."
        }
    }
}

def classify_medical_question(user_query: str) -> Tuple[str, str]:
    """Classify the user's medical question using NLP patterns"""
    
    query_lower = user_query.lower()
    
    # Find the question type
    question_type = None
    for q_type, patterns in QUESTION_CLASSIFICATION.items():
        for keyword in patterns["keywords"]:
            if keyword in query_lower:
                question_type = q_type
                break
        if question_type:
            break
    
    # Find the medical topic
    medical_topic = None
    for topic in INTELLIGENT_MEDICAL_KB.keys():
        if topic in query_lower:
            medical_topic = topic
            break
    
    return question_type, medical_topic

def generate_intelligent_response(question_type: str, medical_topic: str, user_query: str) -> str:
    """Generate intelligent response based on question classification"""
    
    if not question_type or not medical_topic:
        return generate_fallback_response(user_query)
    
    if medical_topic in INTELLIGENT_MEDICAL_KB and question_type in INTELLIGENT_MEDICAL_KB[medical_topic]:
        info = INTELLIGENT_MEDICAL_KB[medical_topic][question_type]
        
        # Apply structured answer framework based on question type
        response = f"# **{medical_topic.replace('_', ' ').title()}**\n\n"
        
        # 1. INTRODUCTION
        response += f"## **Introduction**\n{info['intro']}\n\n"
        
        # 2. CORE INFORMATION
        response += "## **Core Information**\n\n"
        response += f"{info['core_info']}\n\n"
        
        # 3. KEY POINTS
        if 'key_points' in info:
            response += "## **Key Points**\n\n"
            for point in info['key_points']:
                response += f"• {point}\n"
            response += "\n"
        
        # 4. SPECIAL NOTES (if applicable)
        if 'variation_note' in info:
            response += "## **Important Note**\n\n"
            response += f"⚠️ **{info['variation_note']}**\n\n"
        
        if 'note' in info:
            response += "## **Note**\n\n"
            response += f"ℹ️ **{info['note']}**\n\n"
        
        if 'warning' in info:
            response += "## **Warning**\n\n"
            response += f"🚨 **{info['warning']}**\n\n"
        
        # 5. SAFETY DISCLAIMER
        response += "## **Safety Disclaimer**\n\n"
        response += "⚠️ **This information is for general educational purposes only and does not constitute medical advice.**\n\n"
        response += "• **No diagnosis is provided or implied**\n"
        response += "• **Individual medical care requires professional evaluation**\n"
        response += "• **Consult qualified healthcare providers for medical decisions**\n"
        response += "• **Emergency situations require immediate medical attention**\n\n"
        
        return response
    
    else:
        return generate_fallback_response(user_query)

def generate_fallback_response(user_query: str) -> str:
    """Generate response when question type or topic is not recognized"""
    
    available_topics = list(INTELLIGENT_MEDICAL_KB.keys())
    available_topics_formatted = [topic.replace('_', ' ').title() for topic in available_topics]
    
    response = f"# **Medical Information Request**\n\n"
    response += f"I understand you're asking about **{user_query}**, but I need to better understand your question to provide the most helpful response.\n\n"
    
    response += "## **How to Ask Medical Questions**\n\n"
    response += "Try asking in these formats:\n\n"
    response += "• **Definition**: \"What is diabetes?\"\n"
    response += "• **Causes**: \"What causes hypertension?\"\n"
    response += "• **Symptoms**: \"What are the symptoms of diabetes?\"\n"
    response += "• **Prevention**: \"How can I prevent heart disease?\"\n"
    response += "• **Treatment**: \"How is diabetes treated?\"\n"
    response += "• **Complications**: \"What happens if hypertension is untreated?\"\n"
    response += "• **Lifestyle**: \"What foods should I eat for diabetes?\"\n\n"
    
    response += "## **Available Topics**\n\n"
    for topic in available_topics_formatted:
        response += f"• **{topic}**\n"
    response += "\n"
    
    response += "## **Important Note**\n\n"
    response += "⚠️ **This information is for general educational purposes only and does not constitute medical advice.**\n\n"
    
    return response

@cl.on_chat_start
async def start():
    """Initialize the intelligent ChatGPT-style medical information system"""
    
    welcome_message = """# **Intelligent ChatGPT-Style Medical System** 🧠🏥

## **How I Work (Smart Question Classification)**

I'm an **intelligent medical chatbot** that can understand different types of medical questions and provide targeted responses:

### **🔍 Question Classification System:**
1. **Definition/Explanation** → "What is diabetes?"
2. **Causes** → "What causes hypertension?"
3. **Symptoms** → "What are the symptoms of diabetes?"
4. **Prevention** → "How can I prevent heart disease?"
5. **Treatment/Management** → "How is diabetes treated?"
6. **Complications/Risks** → "What happens if untreated?"
7. **Comparison** → "Difference between Type 1 and Type 2?"
8. **Lifestyle/Advice** → "What foods should I eat?"

### **📊 Intelligent Response Framework:**
- **Question Analysis** → I classify your question type
- **Knowledge Retrieval** → I find the right information
- **Structured Response** → I format it perfectly for your question
- **Safety First** → Always includes appropriate disclaimers

### **📚 Available Topics:**
• **Diabetes** - Comprehensive coverage of all question types
• **Hypertension** - Complete information for various queries

### **💬 How to Use:**
Ask any medical question in natural language, and I'll:
- Classify your question type automatically
- Provide targeted, relevant information
- Use the perfect response structure
- Include appropriate safety guidance

**Ask your medical question to see my intelligent classification system in action!**"""
    
    await cl.Message(content=welcome_message).send()

@cl.on_message
async def main(message: cl.Message):
    """Handle medical information requests with intelligent question classification"""
    
    user_query = message.content.strip()
    
    # Step 1: Classify the user's question
    question_type, medical_topic = classify_medical_question(user_query)
    
    # Step 2: Generate intelligent response
    response = generate_intelligent_response(question_type, medical_topic, user_query)
    
    # Send the intelligent response
    await cl.Message(content=response).send()

if __name__ == "__main__":
    cl.run()
