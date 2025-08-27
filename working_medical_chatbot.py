import chainlit as cl
import json
from pathlib import Path

# Simple medical knowledge base
SIMPLE_MEDICAL_KNOWLEDGE = {
    "diabetes": {
        "name": "Diabetes",
        "description": "A chronic disease that affects how your body turns food into energy.",
        "symptoms": ["increased thirst", "frequent urination", "fatigue", "blurred vision"],
        "treatments": ["insulin", "diet", "exercise", "medication"],
        "prevention": ["healthy diet", "regular exercise", "maintain healthy weight"]
    },
    "hypertension": {
        "name": "High Blood Pressure",
        "description": "A condition where blood pressure is consistently elevated.",
        "symptoms": ["headaches", "shortness of breath", "dizziness", "chest pain"],
        "treatments": ["medication", "lifestyle changes", "diet modification"],
        "prevention": ["reduce salt intake", "exercise regularly", "quit smoking"]
    },
    "asthma": {
        "name": "Asthma",
        "description": "A condition that affects the airways in the lungs.",
        "symptoms": ["wheezing", "shortness of breath", "chest tightness", "coughing"],
        "treatments": ["inhalers", "avoiding triggers", "medication"],
        "prevention": ["avoid triggers", "use air purifiers", "regular cleaning"]
    }
}

@cl.on_chat_start
async def start():
    """Initialize the medical chatbot"""
    welcome_msg = """🏥 Welcome to the Medical Chatbot!

I have information about common medical conditions including:
• Diabetes
• Hypertension (High Blood Pressure)
• Asthma

**You can ask me about:**
• Symptoms of conditions
• Treatment options
• Prevention strategies
• General health information

**Examples:**
• "What is diabetes?"
• "Tell me about asthma symptoms"
• "How to prevent high blood pressure"

How can I help you today?"""
    
    await cl.Message(content=welcome_msg).send()

@cl.on_message
async def main(message: cl.Message):
    """Handle user messages"""
    try:
        user_input = message.content.lower()
        
        # Handle special commands
        if "help" in user_input:
            response = """ **HELP - Available Commands**

**Ask about medical conditions:**
• "What is diabetes?"
• "Tell me about asthma"
• "Hypertension information"

**Ask about symptoms:**
• "Diabetes symptoms"
• "Asthma symptoms"
• "High blood pressure symptoms"

**Ask about treatments:**
• "Diabetes treatment"
• "How to treat asthma"
• "Hypertension treatment"

**Ask about prevention:**
• "How to prevent diabetes"
• "Asthma prevention"
• "Prevent high blood pressure"

**Commands:**
• `help` - Show this help message
• `list` - List all available conditions"""
            
        elif "list" in user_input:
            response = "📋 **Available Medical Conditions:**\n\n"
            for condition_id, condition_data in SIMPLE_MEDICAL_KNOWLEDGE.items():
                response += f"• **{condition_data['name']}** - {condition_data['description']}\n"
            response += "\nAsk me about any of these conditions!"
            
        else:
            # Search for medical information
            found_info = False
            response_parts = []
            
            for condition_id, condition_data in SIMPLE_MEDICAL_KNOWLEDGE.items():
                if condition_id in user_input or condition_data['name'].lower() in user_input:
                    found_info = True
                    response_parts.append(f"🏥 **{condition_data['name']}**\n")
                    response_parts.append(f"**Description:** {condition_data['description']}\n")
                    
                    if 'symptoms' in user_input:
                        response_parts.append(f"**Symptoms:**\n")
                        for symptom in condition_data['symptoms']:
                            response_parts.append(f"• {symptom.title()}\n")
                    
                    if 'treatment' in user_input or 'treat' in user_input:
                        response_parts.append(f"**Treatments:**\n")
                        for treatment in condition_data['treatments']:
                            response_parts.append(f"• {treatment.title()}\n")
                    
                    if 'prevent' in user_input or 'prevention' in user_input:
                        response_parts.append(f"**Prevention:**\n")
                        for prevention in condition_data['prevention']:
                            response_parts.append(f"• {prevention.title()}\n")
                    
                    # If no specific aspect requested, show overview
                    if not any(word in user_input for word in ['symptom', 'treatment', 'prevent']):
                        response_parts.append(f"**Symptoms:**\n")
                        for symptom in condition_data['symptoms'][:3]:
                            response_parts.append(f"• {symptom.title()}\n")
                        
                        response_parts.append(f"**Treatments:**\n")
                        for treatment in condition_data['treatments'][:3]:
                            response_parts.append(f"• {treatment.title()}\n")
                        
                        response_parts.append(f"**Prevention:**\n")
                        for prevention in condition_data['prevention'][:3]:
                            response_parts.append(f"• {prevention.title()}\n")
                    
                    response_parts.append(f"\n💡 **Tip:** Ask me about specific aspects like 'symptoms', 'treatments', or 'prevention' for more details!")
                    break
            
            if not found_info:
                response = f"🔍 **Medical Information Search**\n\n"
                response += f"I received your query: '{message.content}'\n\n"
                response += "**Available Topics:**\n"
                response += "• Diabetes\n"
                response += "• Hypertension (High Blood Pressure)\n"
                response += "• Asthma\n\n"
                response += "**Try asking about:**\n"
                response += "• 'What is diabetes?'\n"
                response += "• 'Asthma symptoms'\n"
                response += "• 'How to prevent high blood pressure'\n\n"
                response += "Or type 'help' for more guidance!"
            
            response = "\n".join(response_parts)
        
        await cl.Message(content=response).send()
        
    except Exception as e:
        error_msg = f"❌ **Error Processing Request**\n\nAn error occurred: {str(e)}\n\nPlease try rephrasing your question or type 'help' for guidance."
        await cl.Message(content=error_msg).send()

if __name__ == "__main__":
    print(" Medical Chatbot is ready!")
    print("Run with: chainlit run working_medical_chatbot.py --port 8001")
