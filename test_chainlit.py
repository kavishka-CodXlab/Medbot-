import chainlit as cl
import json
from pathlib import Path
from typing import Dict, List, Any
import re

class EnhancedMedicalChatbot:
    def __init__(self):
        self.medical_knowledge = {}
        self.load_medical_knowledge()
    
    def load_medical_knowledge(self):
        """Load processed medical knowledge"""
        try:
            knowledge_file = Path("processed_medical_knowledge.json")
            if knowledge_file.exists():
                with open(knowledge_file, 'r', encoding='utf-8') as f:
                    self.medical_knowledge = json.load(f)
                print(f"✓ Loaded medical knowledge from {len(self.medical_knowledge)} documents")
            else:
                print("⚠ No processed medical knowledge found. Run medical_data_processor.py first.")
        except Exception as e:
            print(f"✗ Error loading medical knowledge: {e}")
    
    def search_medical_knowledge(self, query: str) -> List[Dict[str, Any]]:
        """Search medical knowledge for relevant information"""
        if not self.medical_knowledge:
            return []
        
        query_lower = query.lower()
        results = []
        
        for doc_name, doc_data in self.medical_knowledge.items():
            relevance_score = 0
            
            # Check if query terms appear in the document
            if query_lower in doc_data['raw_text'].lower():
                relevance_score += 10
            
            # Check medical terms
            for term in doc_data['medical_terms']:
                if query_lower in term.lower():
                    relevance_score += 5
            
            # Check sections
            for section_name, section_content in doc_data['sections'].items():
                if query_lower in section_content.lower():
                    relevance_score += 3
            
            if relevance_score > 0:
                results.append({
                    'document': doc_name,
                    'source': doc_data['source'],
                    'relevance_score': relevance_score,
                    'sections': list(doc_data['sections'].keys()),
                    'medical_terms_count': doc_data['statistics']['unique_medical_terms']
                })
        
        # Sort by relevance score
        results.sort(key=lambda x: x['relevance_score'], reverse=True)
        return results[:5]  # Return top 5 results
    
    def get_medical_summary(self) -> str:
        """Get summary of available medical knowledge"""
        if not self.medical_knowledge:
            return "No medical knowledge available. Please run the data processor first."
        
        summary = "📚 AVAILABLE MEDICAL KNOWLEDGE\n"
        summary += "=" * 40 + "\n\n"
        
        for doc_name, doc_data in self.medical_knowledge.items():
            summary += f"📖 {doc_name}\n"
            summary += f"   📄 Source: {doc_data['source']}\n"
            summary += f"    Content: {doc_data['statistics']['total_words']:,} words\n"
            summary += f"   🏥 Medical Terms: {doc_data['statistics']['unique_medical_terms']}\n"
            summary += f"   📋 Sections: {', '.join(doc_data['sections'].keys())}\n\n"
        
        return summary

# Initialize the enhanced chatbot
medical_chatbot = EnhancedMedicalChatbot()

@cl.on_chat_start
async def start():
    """Initialize the enhanced medical chatbot"""
    try:
        if medical_chatbot.medical_knowledge:
            welcome_msg = f"""🏥 Welcome to the Enhanced Medical Chatbot!

I have access to comprehensive medical knowledge from {len(medical_chatbot.medical_knowledge)} medical documents.

{medical_chatbot.get_medical_summary()}

You can ask me about:
• Medical conditions and symptoms
• Treatment options and procedures
• Medical terminology and concepts
• Information from specific medical documents
• General health questions

How can I assist you today?"""
        else:
            welcome_msg = """🏥 Welcome to the Medical Chatbot!

⚠ Note: Medical knowledge base not loaded.
Please run 'python medical_data_processor.py' first to load medical documents.

I'm still here to help with general questions!"""
        
        await cl.Message(content=welcome_msg).send()
        
    except Exception as e:
        await cl.Message(content=f"Error during startup: {str(e)}").send()

@cl.on_message
async def main(message: cl.Message):
    """Handle user messages with enhanced medical knowledge"""
    try:
        user_input = message.content.lower()
        
        if "summary" in user_input or "overview" in user_input:
            # Provide medical knowledge summary
            response = medical_chatbot.get_medical_summary()
            
        elif "search" in user_input or "find" in user_input:
            # Extract search query
            query = message.content.replace("search", "").replace("find", "").strip()
            if query:
                results = medical_chatbot.search_medical_knowledge(query)
                if results:
                    response = f" Search Results for '{query}':\n\n"
                    for i, result in enumerate(results, 1):
                        response += f"{i}. **{result['document']}** (Score: {result['relevance_score']})\n"
                        response += f"   📄 Source: {result['source']}\n"
                        response += f"   🏥 Medical Terms: {result['medical_terms_count']}\n"
                        response += f"   📋 Sections: {', '.join(result['sections'])}\n\n"
                else:
                    response = f"No relevant medical information found for '{query}'."
            else:
                response = "Please provide a search term. For example: 'search diabetes' or 'find cancer treatment'"
                
        elif "documents" in user_input or "books" in user_input:
            # List available documents
            if medical_chatbot.medical_knowledge:
                response = "📚 Available Medical Documents:\n\n"
                for doc_name, doc_data in medical_chatbot.medical_knowledge.items():
                    response += f"• **{doc_name}**\n"
                    response += f"  - Source: {doc_data['source']}\n"
                    response += f"  - Content: {doc_data['statistics']['total_words']:,} words\n"
                    response += f"  - Medical Terms: {doc_data['statistics']['unique_medical_terms']}\n\n"
            else:
                response = "No medical documents are currently loaded."
                
        elif "help" in user_input:
            response = """🆘 HELP - Available Commands:

• **Search medical information**: "search diabetes" or "find cancer treatment"
• **Get document overview**: "summary" or "overview"
• **List available documents**: "documents" or "books"
• **General questions**: Ask any medical or health-related question

I'll search through the medical knowledge base to find relevant information for you!"""
            
        else:
            # General medical knowledge search
            if medical_chatbot.medical_knowledge:
                results = medical_chatbot.search_medical_knowledge(user_input)
                if results:
                    response = f"🔍 I found relevant medical information for '{message.content}':\n\n"
                    for i, result in enumerate(results[:3], 1):
                        response += f"{i}. **{result['document']}** - {result['source']}\n"
                        response += f"   Relevance Score: {result['relevance_score']}\n"
                        response += f"   Medical Terms: {result['medical_terms_count']}\n\n"
                    response += "Ask me to search for specific terms or request more details!"
                else:
                    response = f"I couldn't find specific medical information for '{message.content}' in the available documents. Try asking about medical conditions, treatments, or use 'search [term]' for targeted searches."
            else:
                response = f"I received your message: '{message.content}'. I'm here to help, though I don't currently have access to the medical knowledge base."
        
        await cl.Message(content=response).send()
        
    except Exception as e:
        await cl.Message(content=f"Error processing your request: {str(e)}").send()
