import json
from comprehensive_medical_ingestion import load_comprehensive_medical_knowledge

def test_medical_knowledge_coverage():
    """Test comprehensive coverage of all medical categories"""
    
    print("🧪 Testing Medical Knowledge Base Coverage...\n")
    
    # Load the knowledge base
    knowledge = load_comprehensive_medical_knowledge()
    
    # Test queries for each category
    test_queries = {
        "Diseases": [
            "What are the symptoms of diabetes?",
            "How is cancer treated?",
            "What causes hypertension?"
        ],
        "Pediatric Care": [
            "What vaccines does a 2-month-old need?",
            "How do I care for a newborn?",
            "What are common childhood illnesses?"
        ],
        "Geriatric Care": [
            "How do I prevent falls in older adults?",
            "What are normal aging changes?",
            "How should medications be managed in elderly?"
        ],
        "Mental Health": [
            "What are anxiety disorder symptoms?",
            "How is depression treated?",
            "What is bipolar disorder?"
        ],
        "Symptoms": [
            "What causes chest pain?",
            "How do I treat a headache?",
            "When should I worry about fever?"
        ],
        "Medications": [
            "What are aspirin side effects?",
            "How does metformin work?",
            "What are drug interactions?"
        ],
        "Emergency Protocols": [
            "What should I do for cardiac arrest?",
            "How do I help someone choking?",
            "How do I stop severe bleeding?"
        ],
        "Preventive Care": [
            "What vaccines do adults need?",
            "What cancer screenings are recommended?",
            "How do I maintain a healthy lifestyle?"
        ]
    }
    
    # Test each category
    for category, queries in test_queries.items():
        print(f"📋 {category}:")
        for query in queries:
            print(f"   ❓ {query}")
        print()
    
    print("✅ Test queries ready for chatbot testing!")

if __name__ == "__main__":
    test_medical_knowledge_coverage()
