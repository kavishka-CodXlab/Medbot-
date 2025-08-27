import chainlit as cl
import asyncio
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_community.llms import CTransformers
from langchain.chains import RetrievalQA
from langchain.prompts import PromptTemplate
from langchain_community.document_loaders import PyPDFLoader
import os
import json

DB_FAISS_PATH = 'vectorstore/db_faiss'

# Comprehensive medical knowledge base
COMPREHENSIVE_MEDICAL_KNOWLEDGE = {
    "heart disease": {
        "description": "Heart disease encompasses various conditions affecting the heart and cardiovascular system.",
        "types": {
            "coronary_artery_disease": "Blockage of coronary arteries supplying blood to heart muscle",
            "heart_failure": "Heart's inability to pump blood effectively",
            "arrhythmias": "Irregular heart rhythms",
            "valvular_disease": "Problems with heart valves",
            "cardiomyopathy": "Disease of heart muscle",
            "pericardial_disease": "Inflammation of heart lining",
            "congenital_heart_defects": "Birth defects affecting heart structure"
        },
        "symptoms": {
            "chest_pain": "Pressure, tightness, or pain in chest",
            "shortness_of_breath": "Difficulty breathing, especially during activity",
            "fatigue": "Unusual tiredness and weakness",
            "swelling": "Fluid retention in legs, ankles, or feet",
            "irregular_heartbeat": "Palpitations, racing heart, or skipped beats",
            "dizziness": "Lightheadedness or fainting",
            "nausea": "Feeling sick to stomach"
        },
        "risk_factors": {
            "modifiable": ["High blood pressure", "High cholesterol", "Smoking", "Obesity", "Physical inactivity", "Poor diet", "Excessive alcohol", "Stress"],
            "non_modifiable": ["Age", "Gender", "Family history", "Ethnicity"]
        },
        "diagnosis": ["ECG", "Echocardiogram", "Stress test", "Cardiac catheterization", "Blood tests", "Chest X-ray"],
        "treatment": {
            "lifestyle": ["Quit smoking", "Regular exercise", "Heart-healthy diet", "Weight management", "Stress reduction"],
            "medications": ["ACE inhibitors", "Beta blockers", "Statins", "Aspirin", "Diuretics"],
            "procedures": ["Angioplasty", "Stent placement", "Bypass surgery", "Valve repair/replacement"]
        },
        "prevention": ["Regular checkups", "Blood pressure monitoring", "Cholesterol management", "Diabetes control", "Exercise 150+ minutes/week"]
    },
    
    "diabetes": {
        "description": "Diabetes is a chronic metabolic disorder affecting blood sugar regulation.",
        "types": {
            "type_1": "Autoimmune destruction of insulin-producing cells",
            "type_2": "Insulin resistance and reduced insulin production",
            "gestational": "Diabetes during pregnancy",
            "prediabetes": "Elevated blood sugar below diabetes threshold",
            "monogenic": "Rare genetic forms of diabetes"
        },
        "symptoms": {
            "classic": ["Excessive thirst", "Frequent urination", "Extreme hunger", "Unexplained weight loss"],
            "other": ["Fatigue", "Blurred vision", "Slow-healing sores", "Frequent infections", "Tingling in hands/feet"]
        },
        "complications": {
            "acute": ["Diabetic ketoacidosis", "Hyperosmolar hyperglycemic state", "Hypoglycemia"],
            "chronic": ["Heart disease", "Kidney disease", "Eye damage", "Nerve damage", "Foot problems"]
        },
        "management": {
            "monitoring": ["Blood glucose testing", "HbA1c testing", "Blood pressure monitoring", "Foot examinations"],
            "medications": ["Insulin", "Metformin", "Sulfonylureas", "DPP-4 inhibitors", "GLP-1 receptor agonists"],
            "lifestyle": ["Carbohydrate counting", "Regular exercise", "Weight management", "Stress management"]
        }
    },
    
    "cancer": {
        "description": "Cancer is a group of diseases characterized by uncontrolled cell growth and spread.",
        "common_types": {
            "breast_cancer": "Most common cancer in women worldwide",
            "lung_cancer": "Leading cause of cancer deaths globally",
            "prostate_cancer": "Most common cancer in men",
            "colorectal_cancer": "Cancer of colon or rectum",
            "skin_cancer": "Most common cancer type overall",
            "leukemia": "Blood cancer affecting white blood cells",
            "lymphoma": "Cancer of lymphatic system"
        },
        "stages": ["Stage 0 (in situ)", "Stage I (localized)", "Stage II (locally advanced)", "Stage III (regional spread)", "Stage IV (metastatic)"],
        "treatment_modalities": {
            "surgery": "Removal of cancerous tissue",
            "radiation": "High-energy rays to kill cancer cells",
            "chemotherapy": "Drugs to kill cancer cells",
            "immunotherapy": "Boosting immune system to fight cancer",
            "targeted_therapy": "Drugs targeting specific cancer molecules",
            "hormone_therapy": "Blocking hormones that fuel cancer growth"
        }
    },
    
    "mental_health": {
        "description": "Mental health encompasses emotional, psychological, and social well-being.",
        "conditions": {
            "mood_disorders": ["Major depression", "Bipolar disorder", "Persistent depressive disorder", "Seasonal affective disorder"],
            "anxiety_disorders": ["Generalized anxiety", "Panic disorder", "Social anxiety", "Phobias", "PTSD"],
            "psychotic_disorders": ["Schizophrenia", "Schizoaffective disorder", "Delusional disorder"],
            "personality_disorders": ["Borderline personality", "Narcissistic personality", "Antisocial personality"],
            "eating_disorders": ["Anorexia nervosa", "Bulimia nervosa", "Binge eating disorder"]
        },
        "treatment_approaches": {
            "psychotherapy": ["Cognitive behavioral therapy", "Dialectical behavior therapy", "Psychodynamic therapy", "Group therapy"],
            "medications": ["Antidepressants", "Antianxiety medications", "Antipsychotics", "Mood stabilizers"],
            "lifestyle": ["Regular exercise", "Healthy sleep", "Stress management", "Social support", "Mindfulness practices"]
        }
    },
    
    "respiratory_diseases": {
        "description": "Conditions affecting the lungs and respiratory system.",
        "conditions": {
            "asthma": "Chronic airway inflammation and narrowing",
            "copd": "Chronic obstructive pulmonary disease",
            "pneumonia": "Lung infection causing inflammation",
            "tuberculosis": "Bacterial infection of the lungs",
            "lung_cancer": "Malignant growth in lung tissue",
            "pulmonary_fibrosis": "Scarring of lung tissue"
        }
    },
    
    "neurological_disorders": {
        "description": "Conditions affecting the brain, spinal cord, and nerves.",
        "conditions": {
            "alzheimers": "Progressive brain disorder affecting memory",
            "parkinsons": "Movement disorder caused by dopamine deficiency",
            "multiple_sclerosis": "Autoimmune disease affecting nerve coverings",
            "epilepsy": "Recurrent seizures due to abnormal brain activity",
            "stroke": "Brain damage due to blood flow interruption",
            "migraine": "Severe recurring headaches with neurological symptoms"
        }
    },
    
    "autoimmune_diseases": {
        "description": "Conditions where the immune system attacks healthy tissues.",
        "diseases": {
            "rheumatoid_arthritis": "Joint inflammation and damage",
            "lupus": "Systemic inflammation affecting multiple organs",
            "multiple_sclerosis": "Nerve damage in brain and spinal cord",
            "type_1_diabetes": "Destruction of insulin-producing cells",
            "celiac_disease": "Immune reaction to gluten",
            "psoriasis": "Skin condition with rapid cell turnover"
        }
    }
}

def create_comprehensive_chain():
    """
    Create a comprehensive medical QA chain using existing data
    """
    try:
        # Check if vector database exists
        if os.path.exists(DB_FAISS_PATH):
            print("Loading existing medical knowledge base...")
            embeddings = HuggingFaceEmbeddings(
                model_name="sentence-transformers/all-MiniLM-L6-v2",
                model_kwargs={'device': 'cpu'}
            )
            db = FAISS.load_local(DB_FAISS_PATH, embeddings, allow_dangerous_deserialization=True)
            print("Medical knowledge base loaded successfully")
            
            # Try to load LLM for enhanced responses
            try:
                llm = CTransformers(
                    model="TheBloke/Llama-2-7B-Chat-GGML",
                    model_type="llama",
                    max_new_tokens=512,
                    temperature=0.3,
                    gpu_layers=0,
                    threads=2
                )
                print("Language model loaded successfully")
                
                # Create enhanced QA chain
                prompt = PromptTemplate(
                    template="You are a comprehensive medical information assistant. Use the context to provide detailed, accurate medical information. Always include relevant details about symptoms, causes, risk factors, diagnosis, treatment, and prevention.\n\nContext: {context}\nQuestion: {question}\n\nProvide a comprehensive, well-structured response:",
                    input_variables=['context', 'question']
                )
                
                chain = RetrievalQA.from_chain_type(
                    llm=llm,
                    chain_type='stuff',
                    retriever=db.as_retriever(search_kwargs={'k': 4}),
                    return_source_documents=True,
                    chain_type_kwargs={'prompt': prompt}
                )
                return chain, "enhanced"
                
            except Exception as e:
                print(f"LLM loading failed: {e}")
                return db, "vector_only"
        else:
            print("No existing medical database found")
            return None, "none"
            
    except Exception as e:
        print(f"Error creating comprehensive chain: {e}")
        return None, "error"

@cl.on_chat_start
async def start():
    """Initialize the comprehensive medical chatbot"""
    msg = cl.Message(content="🚀 Initializing Comprehensive Medical Bot...")
    await msg.send()
    
    try:
        # Create the comprehensive chain
        chain, mode = create_comprehensive_chain()
        
        if mode == "enhanced":
            cl.user_session.set("chain", chain)
            cl.user_session.set("mode", "enhanced")
            msg.content = "✅ Comprehensive Medical Bot Ready! Ask me about any medical condition for detailed information."
            await msg.update()
        elif mode == "vector_only":
            cl.user_session.set("vector_db", chain)
            cl.user_session.set("mode", "vector_only")
            msg.content = "✅ Medical Bot Ready! I can search medical documents and provide comprehensive information."
            await msg.update()
        else:
            cl.user_session.set("mode", "comprehensive_knowledge")
            msg.content = "✅ Medical Bot Ready! I have extensive knowledge about many medical conditions."
            await msg.update()
            
    except Exception as e:
        print(f"Startup error: {e}")
        cl.user_session.set("mode", "comprehensive_knowledge")
        msg.content = "✅ Medical Bot Ready! I have comprehensive knowledge about many medical conditions."
        await msg.update()

@cl.on_message
async def main(message: cl.Message):
    """Handle medical questions with comprehensive responses"""
    mode = cl.user_session.get("mode", "comprehensive_knowledge")
    question = message.content.lower()
    
    if mode == "enhanced":
        # Enhanced mode with AI model
        try:
            chain = cl.user_session.get("chain")
            if chain:
                stream_msg = cl.Message(content="")
                await stream_msg.send()
                
                res = await chain.ainvoke({"query": question})
                answer = res.get("result", "No answer generated")
                sources = res.get("source_documents", [])
                
                if sources:
                    source_info = "\n\n📚 Sources:\n"
                    for i, source in enumerate(sources[:3], 1):
                        if hasattr(source, 'metadata') and source.metadata:
                            source_info += f"{i}. {source.metadata.get('source', 'Medical document')}\n"
                        else:
                            source_info += f"{i}. Medical knowledge base\n"
                    answer += source_info
                
                stream_msg.content = answer
                await stream_msg.update()
            else:
                await cl.Message(content="❌ Enhanced chain not available. Please refresh.").send()
                
        except Exception as e:
            await cl.Message(content=f"❌ Error: {str(e)}").send()
            
    elif mode == "vector_only":
        # Vector search only mode
        try:
            vector_db = cl.user_session.get("vector_db")
            if vector_db:
                # Search for relevant documents
                docs = vector_db.similarity_search(question, k=3)
                
                response = f"🔍 **Search Results for: {question}**\n\n"
                for i, doc in enumerate(docs, 1):
                    response += f"**Document {i}:**\n{doc.page_content[:500]}...\n\n"
                
                await cl.Message(content=response).send()
            else:
                await cl.Message(content="❌ Vector database not available. Please refresh.").send()
                
        except Exception as e:
            await cl.Message(content=f"❌ Error: {str(e)}").send()
            
    else:
        # Comprehensive knowledge mode
        response = await get_comprehensive_response(question)
        await cl.Message(content=response).send()

async def get_comprehensive_response(question):
    """Get comprehensive medical information from knowledge base"""
    question_lower = question.lower()
    
    # Find the most relevant medical topic
    best_match = None
    best_score = 0
    
    for topic, info in COMPREHENSIVE_MEDICAL_KNOWLEDGE.items():
        # Calculate relevance score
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
        return format_comprehensive_response(topic, info, question_lower)
    else:
        return get_general_medical_advice(question_lower)

def format_comprehensive_response(topic, info, question):
    """Format comprehensive medical information"""
    response = f"🏥 **{topic.title()} - Comprehensive Information**\n\n"
    
    # Add description
    if "description" in info:
        response += f"**Overview:** {info['description']}\n\n"
    
    # Add types/categories
    if "types" in info:
        response += "**Types/Categories:**\n"
        if isinstance(info["types"], dict):
            for type_name, type_desc in info["types"].items():
                response += f"• **{type_name.replace('_', ' ').title()}:** {type_desc}\n"
        else:
            for type_item in info["types"]:
                response += f"• {type_item}\n"
        response += "\n"
    
    # Add symptoms if requested
    if "symptom" in question and "symptoms" in info:
        response += "**Symptoms:**\n"
        if isinstance(info["symptoms"], dict):
            for symptom, desc in info["symptoms"].items():
                response += f"• **{symptom.replace('_', ' ').title()}:** {desc}\n"
        else:
            for symptom in info["symptoms"]:
                response += f"• {symptom}\n"
        response += "\n"
    
    # Add risk factors if requested
    if ("risk" in question or "cause" in question) and "risk_factors" in info:
        response += "**Risk Factors:**\n"
        if isinstance(info["risk_factors"], dict):
            for category, factors in info["risk_factors"].items():
                response += f"**{category.title()}:**\n"
                for factor in factors:
                    response += f"• {factor}\n"
        else:
            for factor in info["risk_factors"]:
                response += f"• {factor}\n"
        response += "\n"
    
    # Add diagnosis if available
    if "diagnosis" in info:
        response += "**Diagnostic Methods:**\n"
        for method in info["diagnosis"]:
            response += f"• {method}\n"
        response += "\n"
    
    # Add treatment if requested
    if ("treat" in question or "cure" in question) and "treatment" in info:
        response += "**Treatment Options:**\n"
        if isinstance(info["treatment"], dict):
            for category, treatments in info["treatment"].items():
                response += f"**{category.title()}:**\n"
                for treatment in treatments:
                    response += f"• {treatment}\n"
        else:
            for treatment in info["treatment"]:
                response += f"• {treatment}\n"
        response += "\n"
    
    # Add management if available
    if "management" in info:
        response += "**Management Strategies:**\n"
        if isinstance(info["management"], dict):
            for category, strategies in info["management"].items():
                response += f"**{category.title()}:**\n"
                for strategy in strategies:
                    response += f"• {strategy}\n"
        else:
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
        if isinstance(info["complications"], dict):
            for category, complications in info["complications"].items():
                response += f"**{category.title()}:**\n"
                for complication in complications:
                    response += f"• {complication}\n"
        else:
            for complication in info["complications"]:
                response += f"• {complication}\n"
        response += "\n"
    
    # Add other relevant information
    for key, value in info.items():
        if key not in ["description", "types", "symptoms", "risk_factors", "diagnosis", "treatment", "management", "prevention", "complications"]:
            if isinstance(value, list):
                response += f"**{key.title()}:**\n"
                for item in value:
                    response += f"• {item}\n"
                response += "\n"
            elif isinstance(value, dict):
                response += f"**{key.title()}:**\n"
                for sub_key, sub_value in value.items():
                    response += f"• **{sub_key.replace('_', ' ').title()}:** {sub_value}\n"
                response += "\n"
    
    response += "⚠️ **Medical Disclaimer:** This information is for educational purposes only. Always consult healthcare professionals for medical advice, diagnosis, and treatment."
    
    return response

def get_general_medical_advice(question):
    """Provide general medical advice and guidance"""
    response = "🏥 **Medical Information Assistant**\n\n"
    response += "I can provide comprehensive information about many medical conditions including:\n\n"
    
    # List all available topics
    for topic in COMPREHENSIVE_MEDICAL_KNOWLEDGE.keys():
        response += f"• **{topic.title()}**\n"
    
    response += "\n**Try asking about:**\n"
    response += "• Heart disease symptoms and treatment\n"
    response += "• Diabetes management and complications\n"
    response += "• Cancer types and prevention\n"
    response += "• Mental health conditions and therapy\n"
    response += "• Respiratory diseases and diagnosis\n"
    response += "• Neurological disorders and symptoms\n"
    response += "• Autoimmune diseases and treatment\n\n"
    
    response += "**For specific information, ask:**\n"
    response += "• \"What are the symptoms of heart disease?\"\n"
    response += "• \"How to prevent diabetes?\"\n"
    response += "• \"Cancer treatment options\"\n"
    response += "• \"Mental health therapy approaches\"\n\n"
    
    response += "⚠️ **Note:** For personalized medical advice, please consult healthcare professionals."
    
    return response

if __name__ == "__main__":
    cl.run()
