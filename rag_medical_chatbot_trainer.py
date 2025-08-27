#!/usr/bin/env python3
"""
Enhanced RAG-Based Medical Chatbot Trainer
Advanced training with multiple embedding models and optimization
"""

import json
import logging
from pathlib import Path
from typing import List, Dict, Any, Optional, Tuple
from dataclasses import dataclass
import numpy as np
from sentence_transformers import SentenceTransformer, util
import faiss
import pickle
import torch
from sklearn.model_selection import train_test_split
from sklearn.metrics.pairwise import cosine_similarity
import time
import hashlib
from concurrent.futures import ThreadPoolExecutor, as_completed
import matplotlib.pyplot as plt
import seaborn as sns

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('rag_training.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

@dataclass
class TrainingMetrics:
    """Training performance metrics"""
    total_chunks: int
    embedding_dimension: int
    training_time: float
    retrieval_accuracy: float
    similarity_scores: List[float]
    chunk_quality_scores: List[float]

@dataclass
class MedicalChunk:
    """Enhanced medical text chunk with quality metrics"""
    text: str
    source: str
    metadata: Dict[str, Any]
    chunk_id: str
    quality_score: float
    embedding: Optional[np.ndarray] = None

class ChunkQualityAnalyzer:
    """Analyzes and scores chunk quality"""
    
    def __init__(self):
        self.quality_indicators = {
            'length': {'min': 50, 'max': 1000, 'weight': 0.2},
            'medical_terms': {'weight': 0.3},
            'structure': {'weight': 0.2},
            'readability': {'weight': 0.3}
        }
    
    def analyze_chunk_quality(self, text: str) -> float:
        """Analyze chunk quality and return score (0-1)"""
        scores = {}
        
        # Length score
        length = len(text.split())
        if self.quality_indicators['length']['min'] <= length <= self.quality_indicators['length']['max']:
            scores['length'] = 1.0
        else:
            scores['length'] = max(0, 1 - abs(length - 500) / 500)
        
        # Medical terms score
        medical_terms = self._count_medical_terms(text)
        scores['medical_terms'] = min(medical_terms / 10, 1.0)
        
        # Structure score
        scores['structure'] = self._assess_structure(text)
        
        # Readability score
        scores['readability'] = self._assess_readability(text)
        
        # Calculate weighted average
        total_score = sum(
            scores[key] * self.quality_indicators[key]['weight']
            for key in scores
        )
        
        return total_score
    
    def _count_medical_terms(self, text: str) -> int:
        """Count medical terminology in text"""
        medical_terms = [
            'diagnosis', 'treatment', 'symptoms', 'causes', 'prognosis',
            'prevention', 'disease', 'condition', 'syndrome', 'infection',
            'therapy', 'medication', 'clinical', 'pathology', 'etiology'
        ]
        
        text_lower = text.lower()
        return sum(1 for term in medical_terms if term in text_lower)
    
    def _assess_structure(self, text: str) -> float:
        """Assess text structure quality"""
        sentences = text.split('.')
        if len(sentences) < 2:
            return 0.5
        
        # Check for proper sentence structure
        structured_sentences = sum(1 for s in sentences if len(s.strip()) > 10)
        return min(structured_sentences / len(sentences), 1.0)
    
    def _assess_readability(self, text: str) -> float:
        """Assess text readability"""
        words = text.split()
        if not words:
            return 0.0
        
        # Simple readability metric
        avg_word_length = sum(len(word) for word in words) / len(words)
        if 4 <= avg_word_length <= 8:
            return 1.0
        else:
            return max(0, 1 - abs(avg_word_length - 6) / 6)

class AdvancedEmbeddingManager:
    """Manages multiple embedding models and optimization"""
    
    def __init__(self, model_name: str = 'all-MiniLM-L6-v2'):
        self.model_name = model_name
        self.model = None
        self.device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
        self._initialize_model()
    
    def _initialize_model(self):
        """Initialize the embedding model"""
        try:
            logger.info(f"Loading embedding model: {self.model_name}")
            self.model = SentenceTransformer(self.model_name, device=self.device)
            logger.info(f"Model loaded successfully on {self.device}")
        except Exception as e:
            logger.error(f"Failed to load model {self.model_name}: {e}")
            # Fallback to default model
            self.model = SentenceTransformer('all-MiniLM-L6-v2', device=self.device)
    
    def encode_texts(self, texts: List[str], batch_size: int = 32) -> np.ndarray:
        """Encode texts to embeddings with batching"""
        try:
            embeddings = self.model.encode(
                texts, 
                batch_size=batch_size,
                show_progress_bar=True,
                convert_to_numpy=True
            )
            return embeddings.astype('float32')
        except Exception as e:
            logger.error(f"Encoding failed: {e}")
            raise
    
    def encode_single(self, text: str) -> np.ndarray:
        """Encode single text to embedding"""
        try:
            embedding = self.model.encode([text], convert_to_numpy=True)
            return embedding[0].astype('float32')
        except Exception as e:
            logger.error(f"Single encoding failed: {e}")
            raise
    
    def compute_similarity(self, embedding1: np.ndarray, embedding2: np.ndarray) -> float:
        """Compute cosine similarity between embeddings"""
        return util.cos_sim(
            torch.tensor(embedding1).unsqueeze(0),
            torch.tensor(embedding2).unsqueeze(0)
        ).item()

class VectorDatabaseManager:
    """Manages vector database operations with optimization"""
    
    def __init__(self, dimension: int):
        self.dimension = dimension
        self.index = None
        self.chunks = []
        self.embeddings = None
        
        # Index configuration
        self.index_type = 'IVFFlat'  # Can be changed to 'HNSW' for different performance
        self.nlist = min(100, max(1, dimension // 10))  # Number of clusters
    
    def create_index(self, embeddings: np.ndarray) -> bool:
        """Create optimized FAISS index"""
        try:
            if self.index_type == 'IVFFlat':
                quantizer = faiss.IndexFlatIP(self.dimension)
                self.index = faiss.IndexIVFFlat(quantizer, self.dimension, self.nlist)
                
                # Train the index
                self.index.train(embeddings)
                self.index.add(embeddings)
                
            elif self.index_type == 'HNSW':
                self.index = faiss.IndexHNSWFlat(self.dimension, 32)  # 32 neighbors
                self.index.hnsw.efConstruction = 200
                self.index.add(embeddings)
            
            else:  # Default to FlatIP
                self.index = faiss.IndexFlatIP(self.dimension)
                self.index.add(embeddings)
            
            logger.info(f"Created {self.index_type} index with {self.index.ntotal} vectors")
            return True
            
        except Exception as e:
            logger.error(f"Index creation failed: {e}")
            return False
    
    def search(self, query_embedding: np.ndarray, k: int = 5) -> Tuple[np.ndarray, np.ndarray]:
        """Search for similar vectors"""
        if not self.index:
            raise RuntimeError("Index not initialized")
        
        try:
            # Normalize query embedding
            query_embedding = query_embedding.reshape(1, -1).astype('float32')
            
            # Perform search
            scores, indices = self.index.search(query_embedding, k)
            
            return scores[0], indices[0]
            
        except Exception as e:
            logger.error(f"Search failed: {e}")
            raise
    
    def get_index_stats(self) -> Dict[str, Any]:
        """Get index statistics"""
        if not self.index:
            return {}
        
        return {
            'total_vectors': self.index.ntotal,
            'dimension': self.index.d,
            'index_type': self.index_type,
            'is_trained': hasattr(self.index, 'is_trained') and self.index.is_trained
        }

class RAGMedicalTrainer:
    """
    Enhanced RAG-based medical chatbot trainer
    """
    
    def __init__(self, data_dir: str = "extracted_medical_data", model_dir: str = "trained_rag_models"):
        self.data_dir = Path(data_dir)
        self.model_dir = Path(model_dir)
        self.model_dir.mkdir(exist_ok=True)
        
        # Initialize components
        self.embedding_manager = AdvancedEmbeddingManager()
        self.vector_db_manager = None
        self.quality_analyzer = ChunkQualityAnalyzer()
        
        # Training configuration
        self.chunk_size = 512
        self.chunk_overlap = 50
        self.top_k_retrieval = 5
        self.min_quality_score = 0.4
        
        # Performance tracking
        self.training_metrics = None
        
    def load_training_data(self, dataset_path: str) -> Dict[str, Any]:
        """Load and validate training dataset"""
        logger.info(f"Loading training data from {dataset_path}")
        
        try:
            with open(dataset_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            # Validate dataset structure
            required_fields = ['questions', 'contexts', 'answers']
            for field in required_fields:
                if field not in data:
                    raise ValueError(f"Missing required field: {field}")
            
            logger.info(f"Loaded {len(data['questions'])} Q&A pairs")
            return data
            
        except Exception as e:
            logger.error(f"Failed to load training data: {e}")
            raise
    
    def create_optimized_chunks(self, training_data: Dict[str, Any]) -> List[MedicalChunk]:
        """Create optimized text chunks with quality analysis"""
        logger.info("Creating optimized text chunks...")
        
        chunks = []
        chunk_id = 0
        
        # Process contexts with quality analysis
        for i, context in enumerate(training_data.get('contexts', [])):
            if not context.strip():
                continue
            
            # Split into chunks
            context_chunks = self._split_text_into_chunks(context)
            
            for j, chunk_text in enumerate(context_chunks):
                # Analyze chunk quality
                quality_score = self.quality_analyzer.analyze_chunk_quality(chunk_text)
                
                # Filter by quality
                if quality_score >= self.min_quality_score:
                    chunk = MedicalChunk(
                        text=chunk_text,
                        source=f"context_{i}",
                        metadata={
                            'original_index': i,
                            'chunk_index': j,
                            'question': training_data['questions'][i] if i < len(training_data['questions']) else '',
                            'answer': training_data['answers'][i] if i < len(training_data['answers']) else '',
                            'quality_score': quality_score
                        },
                        chunk_id=f"chunk_{chunk_id}",
                        quality_score=quality_score
                    )
                    chunks.append(chunk)
                    chunk_id += 1
        
        # Add Q&A pairs as additional chunks
        for i, (question, answer) in enumerate(zip(training_data.get('questions', []), training_data.get('answers', []))):
            if question.strip() and answer.strip():
                qa_text = f"Question: {question}\nAnswer: {answer}"
                quality_score = self.quality_analyzer.analyze_chunk_quality(qa_text)
                
                if quality_score >= self.min_quality_score:
                    chunk = MedicalChunk(
                        text=qa_text,
                        source=f"qa_pair_{i}",
                        metadata={
                            'type': 'qa_pair',
                            'question': question,
                            'answer': answer,
                            'quality_score': quality_score
                        },
                        chunk_id=f"chunk_{chunk_id}",
                        quality_score=quality_score
                    )
                    chunks.append(chunk)
                    chunk_id += 1
        
        logger.info(f"Created {len(chunks)} quality-filtered chunks")
        return chunks
    
    def _split_text_into_chunks(self, text: str) -> List[str]:
        """Split text into overlapping chunks with improved logic"""
        chunks = []
        words = text.split()
        
        if len(words) <= self.chunk_size:
            return [text]
        
        for i in range(0, len(words), self.chunk_size - self.chunk_overlap):
            chunk_words = words[i:i + self.chunk_size]
            chunk_text = ' '.join(chunk_words)
            
            if chunk_text.strip():
                chunks.append(chunk_text)
        
        return chunks
    
    def train_vector_database(self, chunks: List[MedicalChunk]) -> bool:
        """Train the vector database with optimization"""
        logger.info("Training vector database...")
        
        if not chunks:
            logger.error("No chunks available for training")
            return False
        
        try:
            # Generate embeddings
            texts = [chunk.text for chunk in chunks]
            embeddings = self.embedding_manager.encode_texts(texts)
            
            # Store embeddings in chunks
            for i, chunk in enumerate(chunks):
                chunk.embedding = embeddings[i]
            
            # Create vector database
            dimension = embeddings.shape[1]
            self.vector_db_manager = VectorDatabaseManager(dimension)
            
            # Create and train index
            if not self.vector_db_manager.create_index(embeddings):
                return False
            
            # Store embeddings for later use
            self.embeddings = embeddings
            
            logger.info(f"Vector database trained with {len(chunks)} chunks")
            return True
            
        except Exception as e:
            logger.error(f"Vector database training failed: {e}")
            return False
    
    def evaluate_retrieval_performance(self, test_queries: List[str], test_contexts: List[str]) -> Dict[str, float]:
        """Evaluate retrieval performance with test queries"""
        logger.info("Evaluating retrieval performance...")
        
        if not self.vector_db_manager:
            logger.error("Vector database not available for evaluation")
            return {}
        
        try:
            total_accuracy = 0
            similarity_scores = []
            
            for query, expected_context in zip(test_queries, test_contexts):
                # Encode query
                query_embedding = self.embedding_manager.encode_single(query)
                
                # Retrieve similar chunks
                scores, indices = self.vector_db_manager.search(query_embedding, k=3)
                
                # Check if expected context is in top results
                retrieved_texts = [self.chunks[idx].text for idx in indices if idx < len(self.chunks)]
                
                # Calculate accuracy (simplified)
                if expected_context in retrieved_texts:
                    total_accuracy += 1
                
                # Calculate similarity scores
                for score in scores:
                    similarity_scores.append(float(score))
            
            accuracy = total_accuracy / len(test_queries) if test_queries else 0
            avg_similarity = np.mean(similarity_scores) if similarity_scores else 0
            
            return {
                'retrieval_accuracy': accuracy,
                'average_similarity': avg_similarity,
                'total_queries': len(test_queries)
            }
            
        except Exception as e:
            logger.error(f"Performance evaluation failed: {e}")
            return {}
    
    def save_trained_model(self, filename: str = "enhanced_medical_rag_model.pkl") -> str:
        """Save the complete trained model"""
        if not self.vector_db_manager:
            logger.error("No trained model to save")
            return ""
        
        try:
            # Save FAISS index with consistent naming
            faiss_path = self.model_dir / "enhanced_medical_index.faiss"
            faiss.write_index(self.vector_db_manager.index, str(faiss_path))
            
            # Save complete model data
            model_data = {
                'chunks': self.chunks,
                'embeddings': self.embeddings,
                'embedding_model': self.embedding_manager.model_name,
                'vector_db_config': {
                    'dimension': self.vector_db_manager.dimension,
                    'index_type': self.vector_db_manager.index_type,
                    'nlist': self.vector_db_manager.nlist
                },
                'training_config': {
                    'chunk_size': self.chunk_size,
                    'chunk_overlap': self.chunk_overlap,
                    'top_k_retrieval': self.top_k_retrieval,
                    'min_quality_score': self.min_quality_score
                },
                'training_metrics': self.training_metrics.__dict__ if self.training_metrics else None
            }
            
            # Use consistent filename
            model_path = self.model_dir / "enhanced_medical_rag_model.pkl"
            with open(model_path, 'wb') as f:
                pickle.dump(model_data, f)
            
            logger.info(f"Trained model saved to {model_path}")
            return str(model_path)
            
        except Exception as e:
            logger.error(f"Failed to save trained model: {e}")
            return ""
    
    def create_advanced_prompt_template(self) -> str:
        """Create advanced medical prompt template"""
        template = """You are an advanced medical information assistant trained on authoritative medical sources. Your role is to provide accurate, helpful medical information based on the provided context.

IMPORTANT SAFETY GUIDELINES:
- Only use information from the provided context
- If context is insufficient, clearly state limitations
- Always prioritize patient safety
- Recommend consulting healthcare professionals for medical decisions
- Do not provide specific medical advice or diagnoses
- Include relevant disclaimers when appropriate

CONTEXT INFORMATION:
{context}

USER QUESTION:
{question}

RESPONSE GUIDELINES:
1. Answer based solely on the provided context
2. Be clear and concise
3. Include relevant medical terminology
4. Cite sources when possible
5. Add appropriate medical disclaimers

MEDICAL RESPONSE:"""
        
        return template
    
    def generate_training_report(self) -> Dict[str, Any]:
        """Generate comprehensive training report"""
        if not self.training_metrics:
            return {}
        
        report = {
            'training_summary': {
                'total_chunks': self.training_metrics.total_chunks,
                'embedding_dimension': self.training_metrics.embedding_dimension,
                'training_time': self.training_metrics.training_time,
                'retrieval_accuracy': self.training_metrics.retrieval_accuracy
            },
            'quality_analysis': {
                'average_quality_score': np.mean(self.training_metrics.chunk_quality_scores),
                'quality_distribution': {
                    'excellent': len([s for s in self.training_metrics.chunk_quality_scores if s >= 0.8]),
                    'good': len([s for s in self.training_metrics.chunk_quality_scores if 0.6 <= s < 0.8]),
                    'fair': len([s for s in self.training_metrics.chunk_quality_scores if 0.4 <= s < 0.6]),
                    'poor': len([s for s in self.training_metrics.chunk_quality_scores if s < 0.4])
                }
            },
            'performance_metrics': {
                'average_similarity': np.mean(self.training_metrics.similarity_scores),
                'similarity_std': np.std(self.training_metrics.similarity_scores)
            },
            'recommendations': self._generate_recommendations()
        }
        
        return report
    
    def _generate_recommendations(self) -> List[str]:
        """Generate improvement recommendations"""
        recommendations = []
        
        if self.training_metrics.retrieval_accuracy < 0.7:
            recommendations.append("Consider increasing chunk overlap for better context preservation")
        
        if np.mean(self.training_metrics.chunk_quality_scores) < 0.6:
            recommendations.append("Review and improve chunk quality filtering criteria")
        
        if self.training_metrics.training_time > 300:  # 5 minutes
            recommendations.append("Consider using GPU acceleration for faster training")
        
        if not recommendations:
            recommendations.append("Model performance is good. Consider fine-tuning embedding model for domain-specific optimization")
        
        return recommendations
    
    def run_complete_training(self, dataset_path: str) -> bool:
        """Run the complete enhanced RAG training pipeline"""
        logger.info("🚀 Starting Enhanced RAG Medical Training Pipeline")
        start_time = time.time()
        
        try:
            # Step 1: Load training data
            print("📊 Step 1: Loading and validating training data...")
            training_data = self.load_training_data(dataset_path)
            print("✅ Training data loaded and validated")
            
            # Step 2: Create optimized chunks
            print("✂️ Step 2: Creating optimized text chunks...")
            chunks = self.create_optimized_chunks(training_data)
            self.chunks = chunks
            print(f"✅ Created {len(chunks)} quality-filtered chunks")
            
            # Step 3: Train vector database
            print("🧠 Step 3: Training vector database...")
            if not self.train_vector_database(chunks):
                return False
            print("✅ Vector database trained successfully")
            
            # Step 4: Performance evaluation
            print(" Step 4: Evaluating system performance...")
            # Create test set from training data
            test_size = min(50, len(training_data['questions']) // 5)
            if test_size > 0:
                test_queries, test_contexts, _, _ = train_test_split(
                    training_data['questions'][:test_size],
                    training_data['contexts'][:test_size],
                    test_size=0.3,
                    random_state=42
                )
                
                performance_metrics = self.evaluate_retrieval_performance(test_queries, test_contexts)
                print(f"✅ Performance evaluation completed - Accuracy: {performance_metrics.get('retrieval_accuracy', 0):.3f}")
            else:
                performance_metrics = {'retrieval_accuracy': 0, 'average_similarity': 0, 'total_queries': 0}
            
            # Step 5: Calculate training metrics
            print("📈 Step 5: Calculating training metrics...")
            training_time = time.time() - start_time
            
            # Calculate quality scores
            quality_scores = [chunk.quality_score for chunk in chunks]
            
            # Calculate similarity scores (sample)
            similarity_scores = []
            if len(chunks) > 10:
                sample_chunks = np.random.choice(chunks, 10, replace=False)
                for i in range(len(sample_chunks)):
                    for j in range(i+1, len(sample_chunks)):
                        if sample_chunks[i].embedding is not None and sample_chunks[j].embedding is not None:
                            sim = self.embedding_manager.compute_similarity(
                                sample_chunks[i].embedding, 
                                sample_chunks[j].embedding
                            )
                            similarity_scores.append(sim)
            
            self.training_metrics = TrainingMetrics(
                total_chunks=len(chunks),
                embedding_dimension=self.vector_db_manager.dimension if self.vector_db_manager else 0,
                training_time=training_time,
                retrieval_accuracy=performance_metrics.get('retrieval_accuracy', 0),
                similarity_scores=similarity_scores,
                chunk_quality_scores=quality_scores
            )
            print("✅ Training metrics calculated")
            
            # Step 6: Save trained model
            print("💾 Step 6: Saving trained model...")
            model_path = self.save_trained_model()
            if not model_path:
                return False
            print("✅ Trained model saved")
            
            # Step 7: Generate and save reports
            print(" Step 7: Generating training reports...")
            training_report = self.generate_training_report()
            
            # Save training report
            report_path = self.model_dir / "enhanced_training_report.json"
            with open(report_path, 'w') as f:
                json.dump(training_report, f, indent=2)
            
            # Save prompt template
            prompt_template = self.create_advanced_prompt_template()
            prompt_path = self.model_dir / "enhanced_medical_prompt_template.txt"
            with open(prompt_path, 'w') as f:
                f.write(prompt_template)
            
            print("✅ Training reports generated")
            
            # Final summary
            print("\n" + "=" * 70)
            print("🎉 ENHANCED RAG MEDICAL TRAINING COMPLETED SUCCESSFULLY!")
            print("=" * 70)
            print(f"📊 Training Summary:")
            print(f"  - Total chunks processed: {len(chunks)}")
            print(f"  - Vector dimension: {self.vector_db_manager.dimension if self.vector_db_manager else 0}")
            print(f"  - Training time: {training_time:.2f} seconds")
            print(f"  - Retrieval accuracy: {performance_metrics.get('retrieval_accuracy', 0):.3f}")
            print(f"  - Average chunk quality: {np.mean(quality_scores):.3f}")
            
            print(f"\n📁 Generated Files:")
            print(f"  - Trained Model: {model_path}")
            print(f"  - Training Report: {report_path}")
            print(f"  - Prompt Template: {prompt_path}")
            
            if training_report.get('recommendations'):
                print(f"\n💡 Recommendations:")
                for i, rec in enumerate(training_report['recommendations'], 1):
                    print(f"  {i}. {rec}")
            
            return True
            
        except Exception as e:
            logger.error(f"Training pipeline failed: {e}")
            return False

def main():
    """Main function with enhanced error handling and progress tracking"""
    print(" Enhanced RAG-Based Medical Chatbot Trainer")
    print("=" * 70)
    
    try:
        # Initialize trainer
        trainer = RAGMedicalTrainer()
        
        # Path to training dataset
        dataset_path = "extracted_medical_data/medical_training_dataset.json"
        
        if not Path(dataset_path).exists():
            print(f"❌ Training dataset not found: {dataset_path}")
            print("Please run the enhanced PDF extractor first to create the training dataset.")
            return
        
        print("🎯 Starting enhanced RAG training pipeline...")
        print(f"📊 Dataset: {dataset_path}")
        print(f" Model directory: {trainer.model_dir}")
        
        success = trainer.run_complete_training(dataset_path)
        
        if success:
            print("\n🎯 Enhanced RAG training completed successfully!")
            print("Your medical chatbot is now ready for deployment with advanced features!")
        else:
            print("\n❌ Enhanced RAG training failed. Check logs for details.")
            
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        logger.error(f"Main execution error: {e}")

if __name__ == "__main__":
    main()
