from langchain_community.document_loaders import PyPDFLoader, DirectoryLoader
from langchain.prompts import PromptTemplate
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_community.llms import CTransformers
from langchain.chains import RetrievalQA
import chainlit as cl
import asyncio
from functools import lru_cache
import torch
import signal
import sys

DB_FAISS_PATH = 'vectorstore/db_faiss'

# Timeout wrapper to prevent hanging
async def with_timeout(coro, timeout_seconds=60):
    """
    Execute coroutine with timeout to prevent hanging
    """
    try:
        return await asyncio.wait_for(coro, timeout=timeout_seconds)
    except asyncio.TimeoutError:
        raise Exception(f"Operation timed out after {timeout_seconds} seconds")

# Optimized prompt template - shorter and more focused
custom_prompt_template = """Answer the question based on the context provided. Be concise and accurate.

Context: {context}
Question: {question}

Answer:"""

def set_custom_prompt():
    """
    Optimized prompt template for faster processing
    """
    prompt = PromptTemplate(template=custom_prompt_template,
                            input_variables=['context', 'question'])
    return prompt

# Optimized retrieval QA chain with better parameters
def retrieval_qa_chain(llm, prompt, db):
    qa_chain = RetrievalQA.from_chain_type(
        llm=llm,
        chain_type='stuff',
        retriever=db.as_retriever(
            search_kwargs={
                'k': 3,  # Increased from 2 for better context
                'fetch_k': 5,  # Fetch more documents initially
                'maximal_marginal_relevance': True,  # Better document selection
                'lambda_mult': 0.5  # Balance between relevance and diversity
            }
        ),
        return_source_documents=True,
        chain_type_kwargs={'prompt': prompt}
    )
    return qa_chain

# Optimized LLM loading with better parameters
@lru_cache(maxsize=1)  # Cache the model to avoid reloading
def load_llm():
    """
    Load and cache the LLM with optimized parameters for speed
    """
    llm = CTransformers(
        model="TheBloke/Llama-2-7B-Chat-GGML",
        model_type="llama",
        max_new_tokens=256,  # Reduced from 512 for faster responses
        temperature=0.3,  # Reduced for more focused answers
        top_p=0.9,  # Add top_p for better quality
        top_k=40,  # Add top_k for faster token selection
        repetition_penalty=1.1,  # Prevent repetitive text
        context_length=2048,  # Limit context for faster processing
        gpu_layers=0,  # Force CPU usage for compatibility
        batch_size=1,  # Optimize batch size
        threads=4  # Use multiple CPU threads
    )
    return llm

# Optimized embeddings with better parameters
@lru_cache(maxsize=1)  # Cache embeddings to avoid reloading
def load_embeddings():
    """
    Load and cache embeddings with optimized parameters and proper device handling
    """
    try:
        # Force CPU usage and handle meta tensor issues
        embeddings = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2",
            model_kwargs={
                'device': 'cpu',
                'trust_remote_code': True
            },
            encode_kwargs={
                'normalize_embeddings': True,
                'batch_size': 16  # Reduced batch size for stability
            }
        )
        
        # Ensure the model is properly loaded to CPU
        if hasattr(embeddings, 'client') and hasattr(embeddings.client, 'to'):
            try:
                embeddings.client = embeddings.client.to('cpu')
            except Exception:
                # If to() fails, try to_empty() for meta tensors
                try:
                    embeddings.client = embeddings.client.to_empty(device='cpu')
                except Exception as e:
                    print(f"Warning: Could not move embeddings to CPU: {e}")
        
        return embeddings
        
    except Exception as e:
        print(f"Error in load_embeddings: {e}")
        # Fallback to basic embeddings
        return HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2",
            model_kwargs={'device': 'cpu'}
        )

# Optimized QA bot with caching
@lru_cache(maxsize=1)  # Cache the entire QA bot
def qa_bot():
    """
    Create and cache the QA bot for faster responses
    """
    embeddings = load_embeddings()
    db = FAISS.load_local(DB_FAISS_PATH, embeddings, allow_dangerous_deserialization=True)
    llm = load_llm()
    qa_prompt = set_custom_prompt()
    qa = retrieval_qa_chain(llm, qa_prompt, db)
    return qa

# Async output function for better performance
async def final_result_async(query):
    """
    Async version of final_result for better performance
    """
    qa_result = qa_bot()
    response = qa_result({'query': query})
    return response

# Optimized Chainlit startup
@cl.on_chat_start
async def start():
    """
    Optimized startup with progress indicators and better error handling
    """
    # Send initial message
    msg = cl.Message(content="🚀 Initializing Medical Bot...")
    await msg.send()
    
    try:
        # Update message to show loading progress
        msg.content = "🔄 Loading embeddings and vector database..."
        await msg.update()
        
        # Load embeddings first
        msg.content = "🔄 Loading embeddings and vector database..."
        await msg.update()
        
        # Load embeddings with timeout
        try:
            embeddings = await with_timeout(asyncio.to_thread(load_embeddings), 30)
        except Exception as e:
            msg.content = f"❌ Error loading embeddings: {str(e)}"
            await msg.update()
            return
        
        msg.content = "🔄 Loading FAISS vector database..."
        await msg.update()
        
        # Load FAISS database with error handling and timeout
        try:
            db = await with_timeout(asyncio.to_thread(FAISS.load_local, DB_FAISS_PATH, embeddings, allow_dangerous_deserialization=True), 30)
        except Exception as e:
            msg.content = f"❌ Error loading vector database: {str(e)}"
            await msg.update()
            return
        
        msg.content = "🔄 Loading Llama2 language model..."
        await msg.update()
        
        # Load LLM with error handling and timeout
        try:
            llm = await with_timeout(asyncio.to_thread(load_llm), 60)
        except Exception as e:
            msg.content = f"❌ Error loading language model: {str(e)}"
            await msg.update()
            return
        
        msg.content = "🔄 Setting up QA chain..."
        await msg.update()
        
        # Create QA chain
        qa_prompt = set_custom_prompt()
        chain = retrieval_qa_chain(llm, qa_prompt, db)
        
        # Store the chain in user session
        cl.user_session.set("chain", chain)
        
        # Update with success message
        msg.content = "✅ Medical Bot Ready! Ask me any medical question."
        await msg.update()
        
    except Exception as e:
        msg.content = f"❌ Error initializing bot: {str(e)}"
        await msg.update()
        # Log the error for debugging
        print(f"Startup error: {e}")
        
        # Create a fallback simple chain for basic functionality
        try:
            msg.content = "🔄 Creating fallback simple bot..."
            await msg.update()
            
            # Create a simple fallback chain
            from langchain.chains import LLMChain
            from langchain.prompts import PromptTemplate
            
            simple_prompt = PromptTemplate(
                input_variables=["question"],
                template="You are a helpful medical assistant. Answer this question: {question}"
            )
            
            # Use a simple LLM if available, otherwise create a mock chain
            try:
                fallback_llm = load_llm()
                fallback_chain = LLMChain(llm=fallback_llm, prompt=simple_prompt)
                cl.user_session.set("chain", fallback_chain)
                cl.user_session.set("fallback_mode", True)
                msg.content = "⚠️ Medical Bot (Fallback Mode) - Basic functionality available"
                await msg.update()
            except:
                # Create a mock chain that gives basic responses
                class MockChain:
                    async def ainvoke(self, inputs, config=None):
                        question = inputs.get("query", "Unknown question")
                        return {
                            "result": f"I'm sorry, I'm currently in fallback mode and cannot provide detailed medical information. Please try refreshing the page or contact a healthcare professional for medical advice. Your question was: {question}",
                            "source_documents": []
                        }
                
                mock_chain = MockChain()
                cl.user_session.set("chain", mock_chain)
                cl.user_session.set("fallback_mode", True)
                msg.content = "⚠️ Medical Bot (Limited Mode) - Please refresh to try full initialization"
                await msg.update()
                
        except Exception as fallback_error:
            print(f"Fallback error: {fallback_error}")
            msg.content = "❌ Bot initialization failed completely. Please refresh the page."
            await msg.update()

# Optimized message handling with streaming
@cl.on_message
async def main(message: cl.Message):
    """
    Optimized message handling with better error handling and streaming
    """
    try:
        # Get the cached chain
        chain = cl.user_session.get("chain")
        
        if not chain:
            await cl.Message(content="❌ Bot not initialized. Please refresh the page.").send()
            return
        
        # Create a streaming message for better UX
        stream_msg = cl.Message(content="")
        await stream_msg.send()
        
        # Configure callback handler for streaming
        cb = cl.AsyncLangchainCallbackHandler(
            stream_final_answer=True,
            answer_prefix_tokens=["FINAL", "ANSWER"]
        )
        cb.answer_reached = True
        
        # Process the query asynchronously - using ainvoke instead of deprecated acall
        try:
            if cl.user_session.get("fallback_mode"):
                # Handle fallback mode
                if hasattr(chain, 'ainvoke'):
                    res = await chain.ainvoke({"query": message.content}, config={"callbacks": [cb]})
                else:
                    # Mock chain
                    res = await chain.ainvoke({"query": message.content})
            else:
                # Main chain
                res = await chain.ainvoke({"query": message.content}, config={"callbacks": [cb]})
        except Exception as e:
            error_msg = f"❌ Error processing query: {str(e)}"
            await cl.Message(content=error_msg).send()
            return
        
        # Extract and format the response - handle different response formats
        if isinstance(res, dict):
            answer = res.get("result", res.get("text", "No answer generated"))
            sources = res.get("source_documents", [])
        else:
            # Handle string responses from fallback chains
            answer = str(res) if res else "No answer generated"
            sources = []
        
        # Format sources more cleanly
        if sources:
            source_info = "\n\n📚 Sources:\n"
            for i, source in enumerate(sources[:2], 1):  # Limit to 2 sources
                if hasattr(source, 'metadata') and source.metadata:
                    source_info += f"{i}. {source.metadata.get('source', 'Unknown source')}\n"
                else:
                    source_info += f"{i}. Document {i}\n"
            answer += source_info
        else:
            answer += "\n\nℹ️ No specific sources found for this query."
        
        # Update the streaming message with final content
        stream_msg.content = answer
        await stream_msg.update()
        
    except Exception as e:
        error_msg = f"❌ Error processing your query: {str(e)}"
        await cl.Message(content=error_msg).send()

# Performance monitoring (optional)
@cl.on_chat_end
async def end():
    """
    Cleanup and performance monitoring
    """
    # Clear any cached resources if needed
    pass

