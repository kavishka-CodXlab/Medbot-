import chainlit as cl
import asyncio
from typing import Dict, List, Optional

# Clean, accurate medical knowledge database
CLEAN_MEDICAL_KNOWLEDGE = {
    "headache": {
        "definition": "Pain or discomfort in the head, scalp, or neck",
        "types": [
            "Tension headache - most common, feels like pressure around head",
            "Migraine - severe, often one-sided with nausea and light sensitivity",
            "Cluster headache - intense pain around one eye, occurs in cycles",
            "Sinus headache - pain in forehead, cheeks, and nose area"
        ],
        "common_causes": [
            "Stress and muscle tension",
            "Dehydration and lack of sleep",
            "Eye strain from screens",
            "Caffeine withdrawal",
            "Skipped meals"
        ],
        "when_to_seek_help": [
            "Severe headache that comes on suddenly",
            "Headache with fever and stiff neck",
            "Headache after head injury",
            "Headache with confusion or difficulty speaking",
            "Headache that doesn't improve with over-the-counter medication"
        ],
        "self_care": [
            "Rest in a quiet, dark room",
            "Stay hydrated with water",
            "Apply cold or warm compress to forehead",
            "Practice relaxation techniques",
            "Take acetaminophen or ibuprofen as directed"
        ]
    },
    
    "fever": {
        "definition": "Body temperature above normal (98.6°F or 37°C)",
        "temperature_ranges": [
            "Normal: 97°F - 99°F (36.1°C - 37.2°C)",
            "Low-grade: 99.1°F - 100.4°F (37.3°C - 38°C)",
            "Moderate: 100.5°F - 102.2°F (38.1°C - 39°C)",
            "High: 102.3°F - 104°F (39.1°C - 40°C)",
            "Very high: Above 104°F (40°C)"
        ],
        "common_causes": [
            "Viral infections (cold, flu)",
            "Bacterial infections",
            "Inflammatory conditions",
            "Heat exhaustion",
            "Certain medications"
        ],
        "when_to_seek_help": [
            "Temperature above 103°F (39.4°C)",
            "Fever lasting more than 3 days",
            "Fever with severe headache or stiff neck",
            "Fever with rash",
            "Fever in infants under 3 months"
        ],
        "self_care": [
            "Rest and stay hydrated",
            "Take acetaminophen or ibuprofen",
            "Use cool compresses",
            "Wear light clothing",
            "Monitor temperature regularly"
        ]
    },
    
    "stomach_pain": {
        "definition": "Pain or discomfort in the abdominal area",
        "types_by_location": [
            "Upper right - may indicate gallbladder or liver issues",
            "Upper left - may indicate stomach or spleen problems",
            "Lower right - may indicate appendicitis",
            "Lower left - may indicate colon issues",
            "Center - may indicate stomach or intestinal problems"
        ],
        "common_causes": [
            "Indigestion and gas",
            "Food poisoning",
            "Stomach virus",
            "Irritable bowel syndrome (IBS)",
            "Constipation or diarrhea"
        ],
        "when_to_seek_help": [
            "Severe, sudden pain",
            "Pain lasting more than 24 hours",
            "Pain with vomiting or bloody stools",
            "Pain with fever above 101°F",
            "Pain that prevents normal activities"
        ],
        "self_care": [
            "Rest and avoid solid foods initially",
            "Drink clear liquids (water, broth)",
            "Eat bland foods when ready (rice, toast, bananas)",
            "Avoid spicy, fatty, or dairy foods",
            "Use heating pad for comfort"
        ]
    },
    
    "diabetes": {
        "definition": "A chronic condition where the body cannot properly regulate blood sugar levels",
        "types": [
            "Type 1 - Body doesn't produce insulin (usually diagnosed in children/young adults)",
            "Type 2 - Body doesn't use insulin effectively (most common, often lifestyle-related)",
            "Gestational - Occurs during pregnancy, usually resolves after birth"
        ],
        "symptoms": [
            "Frequent urination and thirst",
            "Increased hunger despite eating",
            "Unexplained weight loss",
            "Fatigue and blurred vision",
            "Slow-healing cuts or bruises"
        ],
        "risk_factors": [
            "Family history of diabetes",
            "Being overweight or obese",
            "Physical inactivity",
            "Poor diet high in processed foods",
            "Age (risk increases with age)"
        ],
        "management": [
            "Monitor blood sugar regularly",
            "Take medications as prescribed",
            "Follow a balanced meal plan",
            "Exercise regularly",
            "Maintain healthy weight"
        ]
    },
    
    "hypertension": {
        "definition": "High blood pressure - consistently elevated blood pressure above normal levels",
        "blood_pressure_categories": [
            "Normal: Less than 120/80 mmHg",
            "Elevated: 120-129/80 mmHg",
            "Stage 1: 130-139/80-89 mmHg",
            "Stage 2: 140/90 mmHg or higher",
            "Crisis: 180/120 mmHg or higher"
        ],
        "causes": [
            "High salt intake",
            "Lack of physical activity",
            "Obesity and stress",
            "Excessive alcohol consumption",
            "Family history"
        ],
        "complications": [
            "Heart disease and heart attack",
            "Stroke and kidney disease",
            "Vision problems",
            "Cognitive decline"
        ],
        "prevention": [
            "Reduce salt intake (less than 2,300mg daily)",
            "Eat heart-healthy diet (fruits, vegetables, lean proteins)",
            "Exercise regularly (150 minutes per week)",
            "Maintain healthy weight",
            "Limit alcohol and quit smoking"
        ]
    }
}

def create_clean_response(query: str) -> str:
    """Create a clean, clear, and accurate medical response"""
    
    query_lower = query.lower()
    
    # Find matching medical topic
    matched_topic = None
    for topic in CLEAN_MEDICAL_KNOWLEDGE.keys():
        if topic in query_lower or any(word in query_lower for word in topic.split('_')):
            matched_topic = topic
            break
    
    if matched_topic:
        info = CLEAN_MEDICAL_KNOWLEDGE[matched_topic]
        
        response = f"# **{matched_topic.replace('_', ' ').title()}**\n\n"
        
        # Definition
        response += f"## **What is it?**\n{info['definition']}\n\n"
        
        # Types (if available)
        if 'types' in info:
            response += "## **Types**\n"
            for i, type_info in enumerate(info['types'], 1):
                response += f"{i}. {type_info}\n"
            response += "\n"
        
        # Temperature ranges (for fever)
        if 'temperature_ranges' in info:
            response += "## **Temperature Ranges**\n"
            for range_info in info['temperature_ranges']:
                response += f"• {range_info}\n"
            response += "\n"
        
        # Location types (for stomach pain)
        if 'types_by_location' in info:
            response += "## **Types by Location**\n"
            for location_info in info['types_by_location']:
                response += f"• {location_info}\n"
            response += "\n"
        
        # Common causes
        if 'common_causes' in info:
            response += "## **Common Causes**\n"
            for cause in info['common_causes']:
                response += f"• {cause}\n"
            response += "\n"
        
        # Risk factors
        if 'risk_factors' in info:
            response += "## **Risk Factors**\n"
            for risk in info['risk_factors']:
                response += f"• {risk}\n"
            response += "\n"
        
        # Symptoms
        if 'symptoms' in info:
            response += "## **Symptoms**\n"
            for symptom in info['symptoms']:
                response += f"• {symptom}\n"
            response += "\n"
        
        # Complications
        if 'complications' in info:
            response += "## **Potential Complications**\n"
            for complication in info['complications']:
                response += f"• {complication}\n"
            response += "\n"
        
        # When to seek help
        if 'when_to_seek_help' in info:
            response += "## **When to Seek Medical Help**\n"
            for warning in info['when_to_seek_help']:
                response += f"⚠️ {warning}\n"
            response += "\n"
        
        # Self-care
        if 'self_care' in info:
            response += "## **Self-Care Measures**\n"
            for care in info['self_care']:
                response += f"✅ {care}\n"
            response += "\n"
        
        # Management
        if 'management' in info:
            response += "## **Management Strategies**\n"
            for strategy in info['management']:
                response += f"📋 {strategy}\n"
            response += "\n"
        
        # Prevention
        if 'prevention' in info:
            response += "## **Prevention**\n"
            for prevention in info['prevention']:
                response += f"🛡️ {prevention}\n"
            response += "\n"
        
        # Next steps
        response += "## **Next Steps**\n\n"
        response += "• **Monitor your symptoms** and track any changes\n"
        response += "• **Follow self-care measures** as appropriate\n"
        response += "• **Contact your healthcare provider** if symptoms worsen or persist\n"
        response += "• **Seek emergency care** for severe symptoms\n\n"
        
        return response
    
    else:
        # Response for unknown topics
        available_topics = list(CLEAN_MEDICAL_KNOWLEDGE.keys())
        available_topics_formatted = [topic.replace('_', ' ').title() for topic in available_topics]
        
        response = f"# **Medical Information Request**\n\n"
        response += f"I don't have specific information about **{query}** in my current database.\n\n"
        response += "## **Available Topics**\n\n"
        for topic in available_topics_formatted:
            response += f"• **{topic}**\n"
        response += "\n"
        response += "## **How to Get Help**\n\n"
        response += "• **Ask about one of the topics above** for detailed information\n"
        response += "• **Consult your healthcare provider** for specific medical advice\n"
        response += "• **Use emergency services** for urgent medical situations\n\n"
        
        return response

@cl.on_chat_start
async def start():
    """Initialize the clean medical information system"""
    
    welcome_message = """# **Clean Medical Information System** 🏥

## **What I Provide**
Clear, accurate, and well-organized medical information for educational purposes.

## **Available Topics**
• **Headache** - Types, causes, and self-care
• **Fever** - Temperature ranges and when to seek help
• **Stomach Pain** - Location-based information and care
• **Diabetes** - Types, symptoms, and management
• **Hypertension** - Blood pressure categories and prevention

## **How to Use**
Simply ask about any of these topics, and I'll provide:
✅ **Clear definitions**  
✅ **Organized information**  
✅ **Practical self-care tips**  
✅ **Warning signs** to watch for  
✅ **Next steps** for your situation  

## **Important Note**
This information is for education only. Always consult healthcare professionals for medical advice.

**Ask about any medical topic to get started!**"""
    
    await cl.Message(content=welcome_message).send()

@cl.on_message
async def main(message: cl.Message):
    """Handle medical information requests with clean, clear responses"""
    
    user_query = message.content.strip()
    
    # Create clean, accurate response
    response = create_clean_response(user_query)
    
    # Send the response
    await cl.Message(content=response).send()

if __name__ == "__main__":
    cl.run()
