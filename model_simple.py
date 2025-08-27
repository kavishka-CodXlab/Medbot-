import chainlit as cl
import asyncio
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_community.llms import CTransformers
from langchain.chains import RetrievalQA
from langchain.prompts import PromptTemplate
import os

DB_FAISS_PATH = 'vectorstore/db_faiss'

# Simple prompt template
prompt_template = """Answer the medical question based on the context provided. Be helpful and accurate.

Context: {context}
Question: {question}

Answer:"""

def create_simple_chain():
    """
    Create a simple, robust QA chain with error handling
    """
    try:
        # Load embeddings with error handling
        print("Loading embeddings...")
        embeddings = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2",
            model_kwargs={'device': 'cpu'}
        )
        print("Embeddings loaded successfully")
        
        # Load FAISS database
        print("Loading FAISS database...")
        if os.path.exists(DB_FAISS_PATH):
            db = FAISS.load_local(DB_FAISS_PATH, embeddings, allow_dangerous_deserialization=True)
            print("FAISS database loaded successfully")
        else:
            print("FAISS database not found, creating mock database")
            db = None
        
        # Load LLM with error handling
        print("Loading language model...")
        try:
            llm = CTransformers(
                model="TheBloke/Llama-2-7B-Chat-GGML",
                model_type="llama",
                max_new_tokens=256,
                temperature=0.3,
                gpu_layers=0,
                threads=2
            )
            print("Language model loaded successfully")
        except Exception as e:
            print(f"Error loading LLM: {e}")
            llm = None
        
        # Create chain
        if db and llm:
            prompt = PromptTemplate(template=prompt_template, input_variables=['context', 'question'])
            chain = RetrievalQA.from_chain_type(
                llm=llm,
                chain_type='stuff',
                retriever=db.as_retriever(search_kwargs={'k': 2}),
                return_source_documents=True,
                chain_type_kwargs={'prompt': prompt}
            )
            return chain, "full"
        else:
            return None, "limited"
            
    except Exception as e:
        print(f"Error creating chain: {e}")
        return None, "error"

@cl.on_chat_start
async def start():
    """
    Initialize the chatbot
    """
    msg = cl.Message(content="🚀 Starting Medical Bot...")
    await msg.send()
    
    try:
        # Create the chain
        chain, mode = create_simple_chain()
        
        if mode == "full":
            cl.user_session.set("chain", chain)
            cl.user_session.set("mode", "full")
            msg.content = "✅ Medical Bot Ready! Ask me any medical question."
            await msg.update()
        elif mode == "limited":
            cl.user_session.set("mode", "limited")
            msg.content = "⚠️ Medical Bot (Limited Mode) - Basic responses available"
            await msg.update()
        else:
            cl.user_session.set("mode", "error")
            msg.content = "❌ Medical Bot failed to initialize. Basic mode available."
            await msg.update()
            
    except Exception as e:
        print(f"Startup error: {e}")
        cl.user_session.set("mode", "error")
        msg.content = f"❌ Error: {str(e)}. Basic mode available."
        await msg.update()

@cl.on_message
async def main(message: cl.Message):
    """
    Handle user messages
    """
    mode = cl.user_session.get("mode", "error")
    
    if mode == "full":
        # Full mode with vector search
        try:
            chain = cl.user_session.get("chain")
            if chain:
                # Create streaming message
                stream_msg = cl.Message(content="")
                await stream_msg.send()
                
                # Process query
                res = await chain.ainvoke({"query": message.content})
                
                # Format response
                answer = res.get("result", "No answer generated")
                sources = res.get("source_documents", [])
                
                if sources:
                    source_info = "\n\n📚 Sources:\n"
                    for i, source in enumerate(sources[:2], 1):
                        if hasattr(source, 'metadata') and source.metadata:
                            source_info += f"{i}. {source.metadata.get('source', 'Unknown source')}\n"
                        else:
                            source_info += f"{i}. Document {i}\n"
                    answer += source_info
                
                stream_msg.content = answer
                await stream_msg.update()
            else:
                await cl.Message(content="❌ Chain not available. Please refresh.").send()
                
        except Exception as e:
            await cl.Message(content=f"❌ Error: {str(e)}").send()
            
    elif mode == "limited":
        # Limited mode with basic responses
        basic_responses = {
            "heart disease": "Heart disease refers to various conditions affecting the heart and blood vessels. Common types include coronary artery disease, heart failure, and arrhythmias. Symptoms may include chest pain, shortness of breath, fatigue, and swelling in the legs. Risk factors include high blood pressure, high cholesterol, smoking, diabetes, and obesity. Prevention involves maintaining a healthy lifestyle with regular exercise, balanced diet, and avoiding smoking.",
            "diabetes": "Diabetes is a chronic condition where the body cannot properly regulate blood sugar levels. Type 1 diabetes occurs when the pancreas produces little or no insulin. Type 2 diabetes occurs when the body becomes resistant to insulin. Symptoms include increased thirst, frequent urination, hunger, fatigue, and blurred vision. Management involves diet, exercise, medication, and blood sugar monitoring.",
            "hypertension": "Hypertension (high blood pressure) is a condition where blood pressure is consistently elevated. It's often called the 'silent killer' because it may not show symptoms. Risk factors include age, family history, obesity, lack of exercise, high salt diet, and stress. Treatment includes lifestyle changes and medication to lower blood pressure and reduce cardiovascular risk."
        }
        
        question = message.content.lower()
        response = "I'm in limited mode and can provide basic medical information. For specific medical advice, please consult a healthcare professional. "
        
        for key, info in basic_responses.items():
            if key in question:
                response += f"\n\n{info}"
                break
        else:
            response += "I can provide information about heart disease, diabetes, and hypertension. Please ask about these topics or consult a doctor for other medical questions."
        
        await cl.Message(content=response).send()
        
    else:
        # Error mode
        await cl.Message(content="❌ Bot is in error mode. Please refresh the page to try again.").send()

if __name__ == "__main__":
    cl.run()
