#!/usr/bin/env python3
"""
Enhanced RAG-Based Medical Chatbot
Advanced medical chatbot with safety features, context management, and performance optimization
"""

import json
import logging
from pathlib import Path
from typing import List, Dict, Any, Optional, Tuple
from dataclasses import dataclass
import torch
from sentence_transformers import SentenceTransformer, util
import faiss
import pickle
from datetime import datetime
import re
import numpy as np
from collections import deque
import time

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('medical_chatbot.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

@dataclass
class ChatResponse:
    """Enhanced structured chat response"""
    answer: str
    sources: List[str]
    confidence: float
    metadata: Dict[str, Any]
    safety_alerts: List[str]
    response_time: float
    context_used: List[str]

@dataclass
class ChatSession:
    """Chat session management"""
    session_id: str
    start_time: datetime
    messages: deque
    user_profile: Dict[str, Any]
    medical_context: Dict[str, Any]
    
    def __init__(self, session_id: str):
        self.session_id = session_id
        self.start_time = datetime.now()
        self.messages = deque(maxlen=100)  # Keep last 100 messages
        self.user_profile = {}
        self.medical_context = {}

class MedicalSafetyChecker:
    """Advanced medical safety monitoring system"""
    
    def __init__(self):
        self.emergency_keywords = {
            'high_priority': [
                'emergency', 'urgent', 'severe', 'critical', 'immediate',
                'call 911', 'emergency room', 'hospital', 'doctor now'
            ],
            'medium_priority': [
                'pain', 'bleeding', 'fever', 'dizziness', 'nausea',
                'shortness of breath', 'chest pain', 'headache'
            ],
            'low_priority': [
                'mild', 'slight', 'minor', 'manageable', 'controlled'
            ]
        }
        
        self.medical_advice_patterns = [
            r'take\s+\w+',
            r'use\s+\w+',
            r'apply\s+\w+',
            r'diagnose\s+\w+',
            r'treat\s+\w+',
            r'prescribe\s+\w+'
        ]
        
        self.safety_disclaimers = {
            'emergency': "⚠️ EMERGENCY: This requires immediate medical attention. Call 911 or go to the nearest emergency room.",
            'medical_advice': "⚠️ SAFETY: This information is for educational purposes only. Consult healthcare professionals for medical advice.",
            'general': "ℹ️ INFORMATION: This is educational content. Always consult qualified healthcare professionals."
        }
    
    def check_safety(self, query: str, response: str) -> Dict[str, Any]:
        """Comprehensive safety check"""
        safety_issues = []
        alert_level = 'none'
        
        # Check for emergency keywords
        query_lower = query.lower()
        response_lower = response.lower()
        
        for priority, keywords in self.emergency_keywords.items():
            for keyword in keywords:
                if keyword in query_lower or keyword in response_lower:
                    safety_issues.append(f"Contains {priority} keyword: {keyword}")
                    if priority == 'high_priority':
                        alert_level = 'emergency'
                    elif priority == 'medium_priority' and alert_level != 'emergency':
                        alert_level = 'warning'
        
        # Check for specific medical advice
        advice_issues = []
        for pattern in self.medical_advice_patterns:
            if re.search(pattern, response_lower):
                advice_issues.append(f"Contains medical advice: {pattern}")
        
        if advice_issues:
            safety_issues.extend(advice_issues)
            if alert_level == 'none':
                alert_level = 'medical_advice'
        
        # Determine appropriate disclaimer
        disclaimer = self.safety_disclaimers.get(alert_level, self.safety_disclaimers['general'])
        
        return {
            'has_safety_issues': len(safety_issues) > 0,
            'alert_level': alert_level,
            'issues': safety_issues,
            'disclaimer': disclaimer,
            'recommendation': self._get_safety_recommendation(alert_level)
        }
    
    def _get_safety_recommendation(self, alert_level: str) -> str:
        """Get safety recommendation based on alert level"""
        recommendations = {
            'emergency': 'Seek immediate medical attention. Call 911 or go to emergency room.',
            'warning': 'Monitor symptoms and consult healthcare provider if they worsen.',
            'medical_advice': 'Consult healthcare professionals for personalized medical advice.',
            'none': 'No immediate safety concerns detected.'
        }
        return recommendations.get(alert_level, recommendations['none'])

class ContextManager:
    """Manages conversation context and medical history"""
    
    def __init__(self, max_context_length: int = 2000):
        self.max_context_length = max_context_length
        self.conversation_history = deque(maxlen=50)
        self.medical_topics = set()
        self.user_preferences = {}
    
    def add_message(self, role: str, content: str, metadata: Dict[str, Any] = None):
        """Add message to conversation history"""
        message = {
            'role': role,
            'content': content,
            'timestamp': datetime.now().isoformat(),
            'metadata': metadata or {}
        }
        self.conversation_history.append(message)
        
        # Extract medical topics
        if role == 'user':
            topics = self._extract_medical_topics(content)
            self.medical_topics.update(topics)
    
    def get_relevant_context(self, current_query: str) -> str:
        """Get relevant context from conversation history"""
        if not self.conversation_history:
            return ""
        
        # Find relevant messages based on current query
        relevant_messages = []
        query_lower = current_query.lower()
        
        for message in reversed(list(self.conversation_history)):
            if message['role'] == 'assistant':
                # Check if message is relevant to current query
                if self._is_relevant(message['content'], query_lower):
                    relevant_messages.append(message['content'])
        
        # Combine relevant context
        context = "\n\n".join(relevant_messages[-3:])  # Last 3 relevant messages
        
        # Truncate if too long
        if len(context) > self.max_context_length:
            context = context[:self.max_context_length] + "..."
        
        return context
    
    def _extract_medical_topics(self, text: str) -> set:
        """Extract medical topics from text"""
        medical_terms = [
            'diabetes', 'hypertension', 'heart disease', 'cancer', 'asthma',
            'depression', 'HIV', 'malaria', 'tuberculosis', 'stroke',
            'obesity', 'arthritis', 'epilepsy', 'multiple sclerosis', 'parkinson'
        ]
        
        text_lower = text.lower()
        return {term for term in medical_terms if term in text_lower}
    
    def _is_relevant(self, message_content: str, query: str) -> bool:
        """Check if message is relevant to current query"""
        # Simple relevance check based on common words
        message_words = set(message_content.lower().split())
        query_words = set(query.split())
        
        common_words = message_words.intersection(query_words)
        return len(common_words) >= 2  # At least 2 common words

class EnhancedRAGMedicalChatbot:
    """
    Enhanced RAG-based medical chatbot with advanced features
    """
    
    def __init__(self, model_dir: str = "trained_rag_models"):
        self.model_dir = Path(model_dir)
        self.embedding_model = None
        self.vector_db_manager = None
        self.chunks = []
        self.prompt_template = ""
        
        # Initialize components
        self.safety_checker = MedicalSafetyChecker()
        self.context_manager = ContextManager()
        
        # Performance tracking
        self.response_times = deque(maxlen=100)
        self.query_count = 0
        
        # Load trained model
        self.load_trained_model()
        
        # Medical disclaimer
        self.medical_disclaimer = """
⚠️ MEDICAL DISCLAIMER:
This information is for educational purposes only and should not replace professional medical advice. 
Always consult with qualified healthcare professionals for medical decisions.
"""
    
    def load_trained_model(self) -> bool:
        """Load the trained RAG model components with fallback support"""
        try:
            # Load embedding model
            self.embedding_model = SentenceTransformer('all-MiniLM-L6-v2')
            
            # Try to load trained model data with fallback options
            model_paths = [
                self.model_dir / "enhanced_medical_rag_model.pkl",
                self.model_dir / "medical_vector_db.pkl",  # Fallback to old format
                self.model_dir / "medical_rag_model.pkl"   # Another fallback
            ]
            
            model_data = None
            model_path = None
            
            for path in model_paths:
                if path.exists():
                    try:
                        with open(path, 'rb') as f:
                            model_data = pickle.load(f)
                        model_path = path
                        logger.info(f"Loaded model from: {path}")
                        break
                    except Exception as e:
                        logger.warning(f"Failed to load from {path}: {e}")
                        continue
            
            if not model_data:
                logger.error("No valid trained model found")
                return False
            
            # Load components
            self.chunks = model_data.get('chunks', [])
            self.embeddings = model_data.get('embeddings', None)
            
            # Load FAISS index with fallback options
            faiss_paths = [
                self.model_dir / "enhanced_medical_index.faiss",
                self.model_dir / "medical_index.faiss",  # Fallback
                self.model_dir / "medical_vector_db.faiss"  # Another fallback
            ]
            
            faiss_loaded = False
            for faiss_path in faiss_paths:
                if faiss_path.exists():
                    try:
                        self.vector_db_manager = faiss.read_index(str(faiss_path))
                        logger.info(f"FAISS index loaded from: {faiss_path}")
                        faiss_loaded = True
                        break
                    except Exception as e:
                        logger.warning(f"Failed to load FAISS from {faiss_path}: {e}")
                        continue
            
            if not faiss_loaded:
                logger.error("No valid FAISS index found")
                return False
            
            # Load prompt template with fallback
            prompt_paths = [
                self.model_dir / "enhanced_medical_prompt_template.txt",
                self.model_dir / "medical_prompt_template.txt",  # Fallback
            ]
            
            prompt_loaded = False
            for prompt_path in prompt_paths:
                if prompt_path.exists():
                    try:
                        with open(prompt_path, 'r') as f:
                            self.prompt_template = f.read()
                        logger.info(f"Prompt template loaded from: {prompt_path}")
                        prompt_loaded = True
                        break
                    except Exception as e:
                        logger.warning(f"Failed to load prompt from {prompt_path}: {e}")
                        continue
            
            if not prompt_loaded:
                logger.warning("No prompt template found, using default")
                self.prompt_template = self._get_default_prompt_template()
            
            logger.info(f"Model loaded successfully with {len(self.chunks)} chunks")
            return True
            
        except Exception as e:
            logger.error(f"Failed to load trained model: {e}")
            return False
    
    def _get_default_prompt_template(self) -> str:
        """Get default prompt template if custom one not found"""
        return """You are a helpful medical information assistant. Your role is to provide accurate, helpful medical information based on the provided context.

IMPORTANT: 
- Only use the information provided in the context below
- If the context doesn't contain enough information to answer the question, say so
- Always prioritize patient safety and recommend consulting healthcare professionals
- Do not provide specific medical advice or diagnoses

Context: {context}

Question: {question}

Answer:"""
    
    def retrieve_relevant_chunks(self, query: str, top_k: int = 5) -> List[Dict[str, Any]]:
        """Retrieve relevant text chunks with enhanced ranking"""
        if not self.vector_db_manager or not self.embedding_model:
            logger.error("Model not properly loaded")
            return []
        
        try:
            # Encode query
            query_embedding = self.embedding_model.encode([query])
            query_embedding = query_embedding.astype('float32')
            
            # Search for similar chunks
            scores, indices = self.vector_db_manager.search(query_embedding, top_k)
            
            results = []
            for i, (score, idx) in enumerate(zip(scores, indices)):
                if idx < len(self.chunks):
                    chunk = self.chunks[idx]
                    
                    # Calculate additional relevance score
                    relevance_score = self._calculate_relevance_score(query, chunk.text, score)
                    
                    results.append({
                        'rank': i + 1,
                        'similarity_score': float(score),
                        'relevance_score': relevance_score,
                        'combined_score': (float(score) + relevance_score) / 2,
                        'text': chunk.text,
                        'source': chunk.source,
                        'metadata': chunk.metadata,
                        'chunk_id': chunk.chunk_id
                    })
            
            # Sort by combined score
            results.sort(key=lambda x: x['combined_score'], reverse=True)
            
            return results
            
        except Exception as e:
            logger.error(f"Retrieval failed: {e}")
            return []
    
    def _calculate_relevance_score(self, query: str, chunk_text: str, similarity_score: float) -> float:
        """Calculate additional relevance score based on content analysis"""
        query_words = set(query.lower().split())
        chunk_words = set(chunk_text.lower().split())
        
        # Word overlap score
        overlap = len(query_words.intersection(chunk_words))
        word_overlap_score = min(overlap / len(query_words), 1.0)
        
        # Medical term density score
        medical_terms = [
            'diagnosis', 'treatment', 'symptoms', 'causes', 'prognosis',
            'prevention', 'disease', 'condition', 'syndrome', 'infection'
        ]
        medical_term_count = sum(1 for term in medical_terms if term in chunk_text.lower())
        medical_density_score = min(medical_term_count / 10, 1.0)
        
        # Combine scores
        relevance_score = (word_overlap_score * 0.6 + medical_density_score * 0.4)
        
        return relevance_score
    
    def generate_response(self, query: str, retrieved_chunks: List[Dict[str, Any]], 
                         conversation_context: str = "") -> str:
        """Generate enhanced response using retrieved chunks and context"""
        if not retrieved_chunks:
            return "I don't have enough information to answer that question. Please consult a healthcare professional."
        
        # Combine retrieved chunks into context
        context_parts = []
        for chunk in retrieved_chunks:
            context_parts.append(f"Source {chunk['rank']}: {chunk['text']}")
        
        context = "\n\n".join(context_parts)
        
        # Add conversation context if available
        if conversation_context:
            context = f"Previous conversation context:\n{conversation_context}\n\nCurrent medical information:\n{context}"
        
        # Format prompt
        prompt = self.prompt_template.format(
            context=context,
            question=query
        )
        
        # Generate response using template-based approach
        response = self._generate_enhanced_response(query, retrieved_chunks, conversation_context)
        
        return response
    
    def _generate_enhanced_response(self, query: str, chunks: List[Dict[str, Any]], 
                                  conversation_context: str) -> str:
        """Generate enhanced response with better structure"""
        # Extract key information from chunks
        relevant_info = []
        sources = []
        
        for chunk in chunks:
            relevant_info.append(chunk['text'])
            sources.append(f"Source {chunk['rank']}")
        
        # Combine information intelligently
        combined_info = self._combine_chunk_information(relevant_info)
        
        # Create structured response
        response_parts = []
        
        # Main answer
        response_parts.append(f"Based on the available medical information:\n\n{combined_info}")
        
        # Source attribution
        if sources:
            response_parts.append(f"\n📚 Sources: {', '.join(sources)}")
        
        # Confidence indicator
        avg_confidence = np.mean([chunk['combined_score'] for chunk in chunks])
        if avg_confidence > 0.8:
            confidence_level = "High"
        elif avg_confidence > 0.6:
            confidence_level = "Medium"
        else:
            confidence_level = "Low"
        
        response_parts.append(f"🎯 Confidence Level: {confidence_level}")
        
        # Add conversation context if relevant
        if conversation_context:
            response_parts.append(f"\n💬 Context: This response considers your previous questions about related medical topics.")
        
        # Add medical disclaimer
        response_parts.append(f"\n{self.medical_disclaimer}")
        
        return "\n".join(response_parts)
    
    def _combine_chunk_information(self, chunk_texts: List[str]) -> str:
        """Intelligently combine information from multiple chunks"""
        if len(chunk_texts) == 1:
            return chunk_texts[0]
        
        # Group chunks by topic/section
        grouped_info = {}
        
        for text in chunk_texts:
            # Simple topic detection
            if 'definition' in text.lower() or 'defined' in text.lower():
                grouped_info['definition'] = text
            elif 'symptoms' in text.lower() or 'signs' in text.lower():
                grouped_info['symptoms'] = text
            elif 'treatment' in text.lower() or 'therapy' in text.lower():
                grouped_info['treatment'] = text
            elif 'diagnosis' in text.lower() or 'test' in text.lower():
                grouped_info['diagnosis'] = text
            else:
                grouped_info.setdefault('general', []).append(text)
        
        # Combine grouped information
        combined_parts = []
        
        for section in ['definition', 'symptoms', 'diagnosis', 'treatment', 'general']:
            if section in grouped_info:
                if section == 'general':
                    # Combine multiple general chunks
                    combined_parts.append("\n".join(grouped_info[section]))
                else:
                    combined_parts.append(grouped_info[section])
        
        return "\n\n".join(combined_parts)
    
    def chat(self, user_query: str, session_id: str = None) -> ChatResponse:
        """Main chat function with enhanced features"""
        start_time = time.time()
        self.query_count += 1
        
        logger.info(f"Processing query #{self.query_count}: {user_query}")
        
        # Add message to context
        self.context_manager.add_message('user', user_query)
        
        # Get conversation context
        conversation_context = self.context_manager.get_relevant_context(user_query)
        
        # Retrieve relevant chunks
        retrieved_chunks = self.retrieve_relevant_chunks(user_query)
        
        # Generate response
        answer = self.generate_response(user_query, retrieved_chunks, conversation_context)
        
        # Add response to context
        self.context_manager.add_message('assistant', answer)
        
        # Check safety
        safety_check = self.safety_checker.check_safety(user_query, answer)
        
        # Calculate response time
        response_time = time.time() - start_time
        self.response_times.append(response_time)
        
        # Create response object
        response = ChatResponse(
            answer=answer,
            sources=[chunk['source'] for chunk in retrieved_chunks],
            confidence=retrieved_chunks[0]['combined_score'] if retrieved_chunks else 0.0,
            metadata={
                'chunks_retrieved': len(retrieved_chunks),
                'safety_check': safety_check,
                'query_type': self._classify_query_type(user_query),
                'query_number': self.query_count,
                'session_id': session_id
            },
            safety_alerts=safety_check['issues'],
            response_time=response_time,
            context_used=[chunk['chunk_id'] for chunk in retrieved_chunks]
        )
        
        return response
    
    def _classify_query_type(self, query: str) -> str:
        """Classify the type of medical query"""
        query_lower = query.lower()
        
        query_patterns = {
            'symptoms': ['symptom', 'sign', 'feel', 'experience'],
            'causes': ['cause', 'risk factor', 'why', 'reason'],
            'treatment': ['treatment', 'therapy', 'medication', 'cure', 'help'],
            'diagnosis': ['diagnosis', 'test', 'check', 'examine'],
            'prevention': ['prevention', 'prevent', 'avoid', 'reduce risk'],
            'emergency': ['emergency', 'urgent', 'immediate', 'now', '911']
        }
        
        for query_type, patterns in query_patterns.items():
            if any(pattern in query_lower for pattern in patterns):
                return query_type
        
        return 'general'
    
    def get_system_info(self) -> Dict[str, Any]:
        """Get comprehensive system information"""
        return {
            'model_type': 'Enhanced RAG (Retrieval-Augmented Generation)',
            'embedding_model': 'all-MiniLM-L6-v2',
            'total_chunks': len(self.chunks),
            'vector_dimension': self.embeddings.shape[1] if hasattr(self, 'embeddings') else 0,
            'safety_features': [
                'Emergency keyword detection',
                'Medical advice filtering',
                'Multi-level safety alerts',
                'Context-aware safety monitoring'
            ],
            'capabilities': [
                'Advanced medical information retrieval',
                'Context-aware responses',
                'Intelligent chunk combination',
                'Conversation history management',
                'Performance tracking and optimization'
            ],
            'performance_metrics': {
                'total_queries': self.query_count,
                'average_response_time': np.mean(self.response_times) if self.response_times else 0,
                'safety_alerts_triggered': sum(1 for rt in self.response_times if rt > 0)
            }
        }
    
    def export_chat_history(self, session_id: str = None) -> Dict[str, Any]:
        """Export chat history for analysis"""
        return {
            'session_id': session_id,
            'export_timestamp': datetime.now().isoformat(),
            'total_queries': self.query_count,
            'response_times': list(self.response_times),
            'conversation_history': list(self.context_manager.conversation_history),
            'medical_topics_discussed': list(self.context_manager.medical_topics),
            'system_performance': {
                'average_response_time': np.mean(self.response_times) if self.response_times else 0,
                'total_processing_time': sum(self.response_times)
            }
        }

def main():
    """Main function with enhanced features and session management"""
    print("🏥 Enhanced RAG-Based Medical Chatbot")
    print("=" * 70)
    
    # Initialize chatbot
    chatbot = EnhancedRAGMedicalChatbot()
    
    if not chatbot.vector_db_manager:
        print("❌ Failed to load trained model")
        print("Please run the enhanced RAG trainer first to create the necessary model files.")
        return
    
    # Display system info
    system_info = chatbot.get_system_info()
    print(f"🤖 Chatbot Type: {system_info['model_type']}")
    print(f"📊 Total Medical Chunks: {system_info['total_chunks']}")
    print(f"🧠 Vector Dimension: {system_info['vector_dimension']}")
    print(f"🛡️ Safety Features: {len(system_info['safety_features'])} active")
    
    print("\n💬 Enhanced chatbot is ready! Type 'quit' to exit.")
    print("👉 Available commands: 'info', 'stats', 'export', 'help'")
    print("=" * 70)
    
    # Generate session ID
    session_id = f"session_{int(time.time())}"
    
    # Interactive chat loop
    while True:
        try:
            user_input = input("\n👤 You: ").strip()
            
            if user_input.lower() in ['quit', 'exit', 'bye']:
                print("👋 Goodbye! Stay healthy!")
                break
            
            if not user_input:
                continue
            
            # Handle special commands
            if user_input.lower() == 'info':
                print(f"\n📊 System Information:")
                for key, value in system_info.items():
                    if isinstance(value, list):
                        print(f"  {key}: {len(value)} items")
                    else:
                        print(f"  {key}: {value}")
                continue
            
            elif user_input.lower() == 'stats':
                print(f"\n📊 Performance Statistics:")
                print(f"  Total queries: {chatbot.query_count}")
                print(f"  Average response time: {np.mean(chatbot.response_times):.3f}s")
                print(f"  Medical topics discussed: {len(chatbot.context_manager.medical_topics)}")
                continue
            
            elif user_input.lower() == 'export':
                export_data = chatbot.export_chat_history(session_id)
                export_path = f"chat_history_{session_id}.json"
                with open(export_path, 'w') as f:
                    json.dump(export_data, f, indent=2)
                print(f"📁 Chat history exported to: {export_path}")
                continue
            
            elif user_input.lower() == 'help':
                print(f"\n📚 Available Commands:")
                print(f"  info - Show system information")
                print(f"  stats - Show performance statistics")
                print(f"  export - Export chat history")
                print(f"  help - Show this help message")
                print(f"  quit - Exit the chatbot")
                continue
            
            # Process medical query
            response = chatbot.chat(user_input, session_id)
            
            print(f"\n🤖 Medical Assistant:")
            print(response.answer)
            
            # Show enhanced metadata
            print(f"\n📊 Response Details:")
            print(f"  Confidence: {response.confidence:.3f}")
            print(f"  Response Time: {response.response_time:.3f}s")
            print(f"  Sources: {', '.join(response.sources)}")
            
            if response.safety_alerts:
                print(f"⚠️ Safety Alerts: {len(response.safety_alerts)} detected")
                for alert in response.safety_alerts[:2]:  # Show first 2 alerts
                    print(f"    - {alert}")
            
        except KeyboardInterrupt:
            print("\n👋 Goodbye! Stay healthy!")
            break
        except Exception as e:
            print(f"\n❌ Error: {e}")
            logger.error(f"Chat error: {e}")

if __name__ == "__main__":
    main()
