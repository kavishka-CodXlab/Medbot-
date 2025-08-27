import chainlit as cl
import asyncio
import requests
import json
from typing import Dict, List, Optional

# Enhanced medical knowledge with friendly, conversational responses
FRIENDLY_MEDICAL_KNOWLEDGE = {
    "heart disease": {
        "title": "❤️ Heart Disease - Your Complete Guide",
        "categories": {
            "What it is": "Heart disease refers to various conditions affecting your heart and blood vessels. Think of it as your heart's way of saying 'I need some TLC!' 😊",
            "Common types": [
                "🫀 Coronary Artery Disease - blocked blood vessels",
                "💓 Heart Failure - heart can't pump effectively", 
                "🫁 Arrhythmia - irregular heartbeat patterns"
            ],
            "Risk factors": [
                "🚬 Smoking (biggest risk!)",
                "🍔 Poor diet and lack of exercise",
                "📊 High blood pressure and cholesterol",
                "🎂 Age and family history"
            ],
            "Prevention tips": [
                "🏃‍♂️ Exercise regularly (even walking helps!)",
                "🥗 Eat heart-healthy foods (fruits, veggies, lean proteins)",
                "🚭 Quit smoking (your heart will thank you!)",
                "🧘‍♀️ Manage stress with meditation or hobbies"
            ]
        },
        "next_steps": "Would you like me to dive deeper into any specific type of heart disease, or shall we chat about prevention strategies? 💪"
    },
    
    "diabetes": {
        "title": "🩸 Diabetes - Let's Break It Down Together!",
        "categories": {
            "What it is": "Diabetes is when your body has trouble managing blood sugar levels. Think of it as your body's sugar regulation system needing a tune-up! 🔧",
            "Types": [
                "1️⃣ Type 1 - Your body doesn't make insulin (usually starts young)",
                "2️⃣ Type 2 - Your body doesn't use insulin well (more common, often lifestyle-related)",
                "🤰 Gestational - Happens during pregnancy"
            ],
            "Symptoms to watch for": [
                "💧 Frequent urination and thirst",
                "🍽️ Increased hunger despite eating",
                "😴 Fatigue and blurred vision",
                "🩸 Slow-healing cuts or bruises"
            ],
            "Management strategies": [
                "📊 Monitor blood sugar regularly",
                "💉 Take medications as prescribed",
                "🥗 Follow a balanced meal plan",
                "🏃‍♂️ Stay active with regular exercise"
            ]
        },
        "next_steps": "Curious about meal planning for diabetes, or want to learn more about blood sugar monitoring? Let me know what interests you most! 🍎"
    },
    
    "hypertension": {
        "title": "📈 Hypertension (High Blood Pressure) - The Silent Health Buddy",
        "categories": {
            "What it is": "Hypertension means your blood pressure is consistently higher than normal. It's called 'the silent killer' because it often shows no symptoms! 😶",
            "Blood pressure numbers": [
                "✅ Normal: Less than 120/80 mmHg",
                "⚠️ Elevated: 120-129/80 mmHg",
                "🔴 High: 130/80 mmHg or higher"
            ],
            "Why it matters": [
                "🫀 Can damage your heart and arteries",
                "🧠 Increases stroke risk",
                "👁️ Can affect your eyes and kidneys",
                "💪 Makes your heart work harder"
            ],
            "Lifestyle changes": [
                "🧂 Reduce salt intake (aim for less than 2,300mg daily)",
                "🥗 DASH diet (fruits, veggies, low-fat dairy)",
                "🏃‍♂️ Regular aerobic exercise",
                "🧘‍♀️ Stress management techniques"
            ]
        },
        "next_steps": "Want to learn about the DASH diet, or shall we chat about stress management techniques? I'm here to help! 🌟"
    },
    
    "cancer": {
        "title": "🦋 Cancer - Let's Talk About It Openly",
        "categories": {
            "What it is": "Cancer happens when cells in your body grow out of control. But here's the good news - early detection and treatment can make a huge difference! 💪",
            "Common types": [
                "🫁 Lung cancer - often linked to smoking",
                "🫀 Breast cancer - affects both men and women",
                "🏃‍♂️ Prostate cancer - common in older men",
                "🩸 Leukemia - blood cancer"
            ],
            "Prevention strategies": [
                "🚭 Don't smoke (or quit if you do)",
                "☀️ Protect your skin from UV radiation",
                "🥗 Eat a healthy, balanced diet",
                "🏃‍♂️ Exercise regularly and maintain healthy weight"
            ],
            "Early detection": [
                "🔍 Regular check-ups and screenings",
                "📋 Know your family history",
                "👀 Pay attention to unusual changes",
                "🏥 Don't ignore persistent symptoms"
            ]
        },
        "next_steps": "Would you like to learn more about specific cancer types, or shall we focus on prevention and early detection strategies? 🌈"
    },
    
    "mental health": {
        "title": "🧠 Mental Health - Your Mind Matters Too!",
        "categories": {
            "What it is": "Mental health is just as important as physical health! It's about how you think, feel, and handle life's ups and downs. 🌈",
            "Common conditions": [
                "😔 Depression - persistent sadness and loss of interest",
                "😰 Anxiety - excessive worry and fear",
                "🔄 Bipolar disorder - extreme mood swings",
                "🧩 ADHD - difficulty focusing and controlling impulses"
            ],
            "Self-care strategies": [
                "😴 Get enough quality sleep",
                "🏃‍♂️ Regular physical activity",
                "🧘‍♀️ Mindfulness and meditation",
                "👥 Stay connected with friends and family"
            ],
            "When to seek help": [
                "📞 If symptoms last more than 2 weeks",
                "🚨 If you have thoughts of self-harm",
                "💬 If daily life is significantly affected",
                "🏥 Talk to a mental health professional"
            ]
        },
        "next_steps": "Want to learn more about specific mental health conditions, or shall we chat about self-care techniques? Remember, it's okay to not be okay sometimes! 💙"
    }
}

# Global data access functions (simplified for friendly responses)
async def get_friendly_global_data(disease_query: str) -> str:
    """Get friendly, conversational global medical data"""
    
    # Simulate getting real-time data with friendly messaging
    friendly_responses = {
        "heart disease": "💝 **Latest from Global Health Sources:**\n\n• **WHO** says heart disease is the #1 cause of death worldwide\n• **CDC** reports that 1 in 4 deaths in the US is from heart disease\n• **Global Research** shows lifestyle changes can prevent 80% of cases!",
        
        "diabetes": "🌍 **Fresh Global Diabetes Insights:**\n\n• **WHO** estimates 422 million people worldwide have diabetes\n• **CDC** reports diabetes affects 1 in 10 Americans\n• **Global Studies** show early detection can prevent complications!",
        
        "hypertension": "🌐 **Worldwide Hypertension Update:**\n\n• **WHO** says 1.13 billion people globally have hypertension\n• **CDC** reports only 1 in 4 people have it under control\n• **International Research** shows diet changes can lower blood pressure naturally!",
        
        "cancer": "🦋 **Global Cancer Research Highlights:**\n\n• **WHO** reports cancer causes 1 in 6 deaths worldwide\n• **CDC** shows early detection improves survival rates significantly\n• **Global Studies** prove prevention strategies really work!",
        
        "mental health": "🌍 **World Mental Health Insights:**\n\n• **WHO** estimates 1 in 4 people will experience mental health issues\n• **Global Research** shows mental health affects physical health\n• **Studies** prove that talking about it helps everyone heal!"
    }
    
    return friendly_responses.get(disease_query.lower(), "🌟 **Global Health Update:**\n\nI'm gathering the latest information from worldwide health sources for you! Stay tuned for fresh insights! ✨")

def create_friendly_response(disease_query: str, include_global: bool = True) -> str:
    """Create a friendly, structured response like ChatGPT"""
    
    # 1. GREETING / ACKNOWLEDGMENT
    greeting = f"Hey there! 😊 Thanks for asking about **{disease_query.title()}** - that's such an important topic to discuss! 💪\n\n"
    
    # 2. CORE RESPONSE / MAIN CONTENT
    if disease_query.lower() in FRIENDLY_MEDICAL_KNOWLEDGE:
        disease_info = FRIENDLY_MEDICAL_KNOWLEDGE[disease_query.lower()]
        
        # Introduction/Context
        intro = f"Let me break this down for you in a way that's easy to understand! 📚\n\n"
        
        # Organized Points with friendly formatting
        content = f"## {disease_info['title']}\n\n"
        
        for category, details in disease_info['categories'].items():
            content += f"### 🔹 **{category}**\n"
            
            if isinstance(details, list):
                for item in details:
                    content += f"{item}\n"
            else:
                content += f"{details}\n"
            content += "\n"
        
        # 3. SUMMARY / SUGGESTION / NEXT STEP
        summary = f"## 🌟 **What's Next?**\n\n{disease_info['next_steps']}\n\n"
        
        # Add global data if requested
        if include_global:
            global_data = asyncio.run(get_friendly_global_data(disease_query))
            summary += f"## 🌍 **Global Health Insights**\n\n{global_data}\n\n"
        
        final_message = f"💡 **Quick Tip:** Knowledge is power when it comes to health! The more you know, the better choices you can make for yourself and your loved ones. 🌈\n\n"
        
        return greeting + intro + content + summary + final_message
    
    else:
        # Friendly response for unknown topics
        return f"{greeting}I'd love to help you learn about **{disease_query}**! 🤔\n\nWhile I don't have specific information about that condition right now, I can help you with:\n\n" + \
               "• **Heart disease** ❤️\n" + \
               "• **Diabetes** 🩸\n" + \
               "• **Hypertension** 📈\n" + \
               "• **Cancer** 🦋\n" + \
               "• **Mental health** 🧠\n\n" + \
               "What would you like to learn about? I'm here to make health information easy and friendly! 😊"

@cl.on_chat_start
async def start():
    """Friendly startup message"""
    welcome_message = """# 🏥 **Welcome to Your Friendly Medical Buddy!** 🌟

Hey there! 👋 I'm so excited to chat with you about health and wellness! 

## 🎯 **What I Can Help You With:**
• **Heart disease** ❤️ - Everything from prevention to management
• **Diabetes** 🩸 - Types, symptoms, and lifestyle tips  
• **Hypertension** 📈 - Understanding blood pressure and healthy living
• **Cancer** 🦋 - Prevention strategies and early detection
• **Mental health** 🧠 - Taking care of your mind and emotions

## 💬 **How to Chat with Me:**
Just ask me anything about these topics! I'll give you friendly, easy-to-understand answers with:
✅ **Clear explanations** 📚
✅ **Practical tips** 💡  
✅ **Global health insights** 🌍
✅ **Next steps** 🚀

**Ready to start learning?** Just type your question below! 😊

*Remember: I'm here to inform and support, but always consult healthcare professionals for medical advice!* 🩺"""
    
    await cl.Message(content=welcome_message).send()

@cl.on_message
async def main(message: cl.Message):
    """Friendly message handler with ChatGPT-like structure"""
    
    user_query = message.content.strip()
    
    # Create friendly response
    response = create_friendly_response(user_query, include_global=True)
    
    # Send the friendly response
    await cl.Message(content=response).send()

if __name__ == "__main__":
    cl.run()
