import chainlit as cl
import traceback
import pandas as pd

# Initialize the enhanced dataset loader and medical knowledge
dataset_loader = None
df = None
medical_knowledge = None

try:
    # Try to load enhanced medical knowledge
    from comprehensive_medical_knowledge import (
        COMPREHENSIVE_MEDICAL_KNOWLEDGE, 
        get_condition_info, 
        search_medical_conditions, 
        get_all_conditions
    )
    medical_knowledge = COMPREHENSIVE_MEDICAL_KNOWLEDGE
    print("✅ Enhanced medical knowledge loaded successfully!")
    print(f"🏥 Available conditions: {len(medical_knowledge)}")
    
    # Try to load healthcare dataset using the NEW method name
    try:
        from enhanced_healthcare_loader import EnhancedHealthcareLoader
        dataset_loader = EnhancedHealthcareLoader()
        
        # Use the NEW method name: load_healthcare_data()
        success = dataset_loader.load_healthcare_data()
        
        if success:
            df = dataset_loader.df
            print("✅ Healthcare dataset loaded successfully!")
            print(f"📊 Dataset shape: {df.shape}")
            print(f"📚 Data source: {dataset_loader.data_source}")
        else:
            print("⚠️  Healthcare dataset loading failed, continuing with enhanced medical knowledge")
            
    except ImportError as e:
        print(f"⚠️  Enhanced dataset loader not available: {e}")
        print("💡 Make sure enhanced_healthcare_loader.py exists")
        print(" Continuing with medical knowledge only...")
    except Exception as e:
        print(f"⚠️  Dataset loading error: {e}")
        print(" Continuing with enhanced medical knowledge only...")
        
except ImportError as e:
    print(f"⚠️  Warning: Could not load enhanced medical knowledge - {e}")
    print("💡 Make sure comprehensive_medical_knowledge.py exists")
    print(" Continuing with basic knowledge...")
except Exception as e:
    print(f"⚠️  Warning: Error loading medical knowledge: {e}")
    print(" Continuing with basic knowledge...")

@cl.on_chat_start
async def start():
    """Initialize the chat with enhanced medical knowledge"""
    try:
        if medical_knowledge is not None:
            conditions = get_all_conditions()
            welcome_msg = f"""🏥 **Welcome to the Enhanced Medical Chatbot!**

✅ **Medical Knowledge Status:** Comprehensive Medical Database Loaded!
📚 **Available Medical Conditions:** {len(conditions)} conditions

🏷️  **Major Categories:**
• Cardiovascular: Heart Disease, Hypertension, Stroke
• Endocrine: Diabetes, Obesity
• Respiratory: Asthma
• Mental Health: Depression, Alzheimer's
• Musculoskeletal: Arthritis
• Oncology: Cancer

🚀 **Enhanced Features:**
• Detailed condition information
• Advanced search capabilities
• Comprehensive symptoms and treatments
• Prevention strategies
• Risk factors and complications

**Available Commands:**
• Ask about any medical condition
• Type 'search [term]' to find conditions
• Type 'list' to see all conditions
• Type 'data' for dataset info (if available)
• Type 'help' for assistance

**Examples:**
• "What is heart disease?"
• "Tell me about diabetes symptoms"
• "How to prevent stroke?"
• "Search for depression"

How can I help you today?"""
        else:
            welcome_msg = """🏥 **Welcome to the Medical Chatbot!**

⚠️  **Status:** Basic medical knowledge only
💡 **To enable enhanced features:**
1. Make sure comprehensive_medical_knowledge.py exists
2. Restart the chatbot
3. Enjoy access to 10+ medical conditions!

🔧 **Current Mode:** Limited medical knowledge
💬 I'm still here to help with basic questions!

**Commands:**
• Type 'help' for assistance
• Type 'status' to check system status
• Ask general medical questions"""
            
        await cl.Message(content=welcome_msg).send()
            
    except Exception as e:
        error_msg = f"❌ Error during startup: {str(e)}\n\nTraceback:\n{traceback.format_exc()}"
        await cl.Message(content=error_msg).send()

@cl.on_message
async def main(message: cl.Message):
    """Handle user messages with enhanced medical knowledge"""
    try:
        user_input = message.content.lower()
        
        # Handle special commands
        if "help" in user_input:
            response = """🏥 **HELP - Enhanced Medical Commands**

**Medical Condition Queries:**
• Ask about any condition: "What is diabetes?"
• Get symptoms: "Diabetes symptoms"
• Treatment options: "How to treat heart disease?"
• Prevention: "How to prevent stroke?"

**Advanced Search:**
• `search [term]` - Find conditions by keyword
• `list` - Show all available conditions
• `data` - Dataset information (if available)

**Examples:**
• "What is Alzheimer's disease?"
• "Search for mental health conditions"
• "Tell me about arthritis treatments"
• "How to prevent cancer?"

**System Commands:**
• `help` - Show this help message
• `status` - Check system status
• `list` - List all medical conditions"""
            
        elif "status" in user_input:
            if medical_knowledge is not None:
                conditions = get_all_conditions()
                dataset_status = "✅ Dataset loaded" if df is not None else "⚠️ Dataset not available"
                data_source = f" ({dataset_loader.data_source})" if dataset_loader and hasattr(dataset_loader, 'data_source') else ""
                
                response = f"""🏥 **System Status: ✅ ENHANCED MODE**

**Medical Knowledge:** ✅ Comprehensive Database Loaded
**Available Conditions:** {len(conditions)} medical conditions
**Coverage:** Cardiovascular, Endocrine, Respiratory, Mental Health, Musculoskeletal, Oncology

**Dataset Status:** {dataset_status}{data_source}
**System:** Running with enhanced medical AI capabilities! 🚀"""
            else:
                response = """🏥 **System Status: ⚠️ BASIC MODE**

**Medical Knowledge:** ❌ Enhanced database not available
**Reason:** Missing comprehensive_medical_knowledge.py file
**Current Coverage:** Limited to basic conditions

**System:** Running in basic mode"""
            
        elif "list" in user_input:
            if medical_knowledge is not None:
                conditions = get_all_conditions()
                response = "📋 **Available Medical Conditions:**\n\n"
                
                # Group by category
                categories = {
                    "Cardiovascular": ["heart_disease", "hypertension", "stroke"],
                    "Endocrine": ["diabetes", "obesity"],
                    "Respiratory": ["asthma"],
                    "Mental Health": ["depression", "alzheimer"],
                    "Musculoskeletal": ["arthritis"],
                    "Oncology": ["cancer"]
                }
                
                for category, condition_keys in categories.items():
                    response += f"**{category}:**\n"
                    for key in condition_keys:
                        if key in medical_knowledge:
                            condition = medical_knowledge[key]
                            response += f"• {condition['name']} - {condition['description'][:80]}...\n"
                    response += "\n"
                
                response += f"**Total:** {len(conditions)} conditions available\nAsk me about any of these!"
            else:
                response = "📋 Enhanced medical knowledge not available. Please ensure comprehensive_medical_knowledge.py exists."
                
        elif user_input.startswith("search "):
            if medical_knowledge is not None:
                search_term = user_input[7:]  # Remove "search " prefix
                results = search_medical_conditions(search_term)
                
                if isinstance(results, list) and len(results) > 0:
                    response = f"""🔍 **Search Results for "{search_term}":**

Found {len(results)} relevant conditions:

"""
                    for i, result in enumerate(results[:5], 1):
                        response += f"**{i}. {result['name']}**\n"
                        response += f"   {result['description']}\n"
                        response += f"   Relevance: {result['relevance_score']} matches\n\n"
                    
                    if len(results) > 5:
                        response += f"... and {len(results) - 5} more results"
                        
                    response += "\n**Ask me about any of these conditions for detailed information!**"
                else:
                    response = f"🔍 No medical conditions found matching '{search_term}'.\n\nTry searching for:\n• Specific conditions (diabetes, heart disease)\n• Symptoms (chest pain, fatigue)\n• Body systems (cardiovascular, respiratory)"
            else:
                response = "🔍 Search functionality requires enhanced medical knowledge. Please ensure comprehensive_medical_knowledge.py exists."
                
        elif "data" in user_input or "dataset" in user_input:
            if df is not None and dataset_loader is not None:
                info = dataset_loader.get_dataset_info()
                data_source = getattr(dataset_loader, 'data_source', 'Unknown source')
                
                response = f"""📚 **Healthcare Dataset Information:**

✅ **Status:** Successfully Loaded
📊 **Dataset Overview:**
- Total records: {info['shape'][0]:,}
- Total columns: {info['shape'][1]}
- Available columns: {', '.join(info['columns'])}

📚 **Data Source:** {data_source}
📚 **Enhanced with:** Comprehensive Medical Knowledge Base
🏥 **Total Medical Coverage:** {len(medical_knowledge) if medical_knowledge else 0} conditions + Dataset"""
            else:
                response = """📚 **Dataset Information:**

⚠️  **Healthcare Dataset:** Not Available
💡 **To enable dataset access:**
1. Ensure enhanced_healthcare_loader.py exists
2. Restart the chatbot
3. Enjoy comprehensive medical data!

✅ **Medical Knowledge:** Enhanced database available
🏥 **Coverage:** 10+ medical conditions with detailed information"""
                
        else:
            # Try to find medical condition information
            if medical_knowledge is not None:
                # Check if user is asking about a specific condition
                condition_info = get_condition_info(user_input)
                
                if condition_info:
                    response = f"""🏥 **{condition_info['name']}**

📖 **Description:** {condition_info['description']}

🔍 **Key Information:**
"""
                    
                    # Add type information if available
                    if 'types' in condition_info:
                        response += f"**Types:** {', '.join(condition_info['types'])}\n\n"
                    elif 'stages' in condition_info:
                        response += f"**Stages:** {', '.join(condition_info['stages'])}\n\n"
                    elif 'bmi_categories' in condition_info:
                        response += f"**BMI Categories:** {', '.join(condition_info['bmi_categories'])}\n\n"
                    elif 'common_types' in condition_info:
                        response += f"**Common Types:** {', '.join(condition_info['common_types'])}\n\n"
                    
                    # Add symptoms
                    if 'symptoms' in condition_info:
                        response += f"**Symptoms:**\n• {chr(10).join(['• ' + symptom for symptom in condition_info['symptoms'][:8]])}\n\n"
                    
                    # Add treatments
                    if 'treatments' in condition_info:
                        response += f"**Treatments:**\n• {chr(10).join(['• ' + treatment for treatment in condition_info['treatments'][:6]])}\n\n"
                    
                    # Add prevention
                    if 'prevention' in condition_info:
                        response += f"**Prevention:**\n• {chr(10).join(['• ' + prevention for prevention in condition_info['prevention'][:6]])}\n\n"
                    
                    # Add risk factors if available
                    if 'risk_factors' in condition_info:
                        response += f"**Risk Factors:**\n• {chr(10).join(['• ' + risk for risk in condition_info['risk_factors'][:6]])}\n\n"
                    
                    response += f"**Ask me for more specific information about symptoms, treatments, or prevention!**"
                    
                else:
                    # Try to find related conditions
                    search_results = search_medical_conditions(user_input)
                    
                    if search_results:
                        response = f"""🔍 **I found some related medical conditions for "{message.content}":**

"""
                        for i, result in enumerate(search_results[:3], 1):
                            response += f"**{i}. {result['name']}**\n"
                            response += f"   {result['description']}\n\n"
                        
                        response += "**Ask me about any of these conditions for detailed information!**"
                    else:
                        response = f"""💬 I received your message: "{message.content}"

🔍 **Medical Search:** No specific conditions found matching your query.

💡 **Try these instead:**
• Ask about specific conditions: "What is diabetes?"
• Search for symptoms: "search chest pain"
• Get condition list: Type 'list'
• Browse categories: "cardiovascular conditions"

**Available Categories:**
• Cardiovascular (heart disease, hypertension, stroke)
• Endocrine (diabetes, obesity)
• Respiratory (asthma)
• Mental Health (depression, Alzheimer's)
• Musculoskeletal (arthritis)
• Oncology (cancer)"""
            else:
                response = f"""💬 I received your message: "{message.content}"

⚠️  **Limited Mode:** Enhanced medical knowledge not available.

💡 **To get comprehensive medical information:**
1. Ensure comprehensive_medical_knowledge.py exists
2. Restart the chatbot
3. Access 10+ medical conditions with detailed information!

**Current Capabilities:**
• Basic medical knowledge
• General health guidance
• System troubleshooting help"""
        
        await cl.Message(content=response).send()
        
    except Exception as e:
        error_msg = f"❌ Error processing your request: {str(e)}\n\nTraceback:\n{traceback.format_exc()}"
        await cl.Message(content=error_msg).send()
