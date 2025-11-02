import sys
import os
import json
from datetime import datetime

# Add the parent directory to the path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from rag.chains import create_rag_chatbot
from rag.vector_store import RAGVectorStore
from functions.enhanced_functions import EnhancedFunctionCalling


class RAGTestSuite:
    """Comprehensive test suite for RAG chatbot system"""
    
    def __init__(self):
        self.rag_chatbot = create_rag_chatbot()
        self.vector_store = self.rag_chatbot.vector_store
        self.enhanced_functions = EnhancedFunctionCalling()
    
    def test_vector_store_initialization(self):
        """Test vector store initialization and statistics"""
        print("=== Testing Vector Store Initialization ===")
        
        stats = self.vector_store.get_statistics()
        print("Vector Store Statistics:")
        print(json.dumps(stats, indent=2, ensure_ascii=False))
        
        # Verify all vector stores are loaded
        for data_type, store in self.vector_store.vector_stores.items():
            if store is None:
                print(f"❌ Vector store for {data_type} is not loaded")
                return False
            else:
                print(f"✅ Vector store for {data_type} is loaded")
        
        print("✅ Vector store initialization test passed\n")
        return True
    
    def test_search_functionality(self):
        """Test basic search functionality"""
        print("=== Testing Search Functionality ===")
        
        test_queries = [
            "Python developer salary in Vietnam",
            "How to improve CV for software engineering",
            "Data science skills requirements",
            "FPT Software company culture"
        ]
        
        for query in test_queries:
            print(f"\nQuery: {query}")
            results = self.vector_store.hybrid_search(query, k=3)
            
            if results:
                print(f"✅ Found {len(results)} results")
                for i, result in enumerate(results):
                    print(f"  Result {i+1}: {result.metadata['data_type']} - {result.page_content[:100]}...")
            else:
                print(f"❌ No results found for query: {query}")
                return False
        
        print("✅ Search functionality test passed\n")
        return True
    
    def test_rag_chain_processing(self):
        """Test RAG chain processing with different query types"""
        print("=== Testing RAG Chain Processing ===")
        
        test_cases = [
            {
                "query": "Lương của lập trình viên Python tại Việt Nam là bao nhiêu?",
                "expected_type": "salary",
                "description": "Salary query"
            },
            {
                "query": "Làm thế nào để cải thiện CV cho vị trí backend developer?",
                "expected_type": "cv_career", 
                "description": "CV improvement query"
            },
            {
                "query": "Kỹ năng nào cần thiết cho data scientist?",
                "expected_type": "skills",
                "description": "Skills query"
            },
            {
                "query": "Quy trình phỏng vấn tại FPT Software như thế nào?",
                "expected_type": "company",
                "description": "Company query"
            }
        ]
        
        for test_case in test_cases:
            print(f"\nTest: {test_case['description']}")
            print(f"Query: {test_case['query']}")
            
            result = self.rag_chatbot.process_query(test_case['query'])
            
            # Check query type classification
            if result['query_type'] == test_case['expected_type']:
                print(f"✅ Query type correctly classified as: {result['query_type']}")
            else:
                print(f"❌ Query type mismatch. Expected: {test_case['expected_type']}, Got: {result['query_type']}")
            
            # Check response quality
            if result['success'] and len(result['answer']) > 50:
                print(f"✅ Response generated successfully ({len(result['answer'])} characters)")
                print(f"Sources: {len(result['sources'])} documents")
            else:
                print(f"❌ Response generation failed: {result['answer']}")
                return False
        
        print("✅ RAG chain processing test passed\n")
        return True
    
    def test_enhanced_function_calling(self):
        """Test enhanced function calling with RAG integration"""
        print("=== Testing Enhanced Function Calling ===")
        
        test_functions = [
            {
                "name": "search_cv_templates",
                "args": {"industry": "software_development", "max_results": 2},
                "description": "Search CV templates"
            },
            {
                "name": "analyze_market_trends", 
                "args": {"industry": "data_science", "trend_category": "salary"},
                "description": "Analyze market trends"
            },
            {
                "name": "compare_salary_benchmarks",
                "args": {"position": "backend developer", "experience_levels": ["mid", "senior"]},
                "description": "Compare salary benchmarks"
            },
            {
                "name": "suggest_learning_path",
                "args": {
                    "current_skills": ["Python", "SQL", "Django"],
                    "target_role": "full-stack developer",
                    "timeline": "medium_term"
                },
                "description": "Suggest learning path"
            }
        ]
        
        for test_func in test_functions:
            print(f"\nTest: {test_func['description']}")
            print(f"Function: {test_func['name']}")
            
            result = self.enhanced_functions.execute_function(
                test_func['name'], 
                test_func['args']
            )
            
            if result and not result.startswith("Error"):
                print(f"✅ Function executed successfully")
                print(f"Response length: {len(result)} characters")
                print(f"Preview: {result[:200]}...")
            else:
                print(f"❌ Function execution failed: {result}")
                return False
        
        print("✅ Enhanced function calling test passed\n")
        return True
    
    def test_conversation_memory(self):
        """Test conversation memory functionality"""
        print("=== Testing Conversation Memory ===")
        
        # Clear any existing memory
        self.rag_chatbot.clear_memory()
        
        conversation_flow = [
            "Tôi muốn trở thành data scientist",
            "Tôi có kỹ năng Python và SQL",
            "Lương của data scientist tại Việt Nam là bao nhiêu?",
            "Cần học thêm kỹ năng gì?"
        ]
        
        for i, query in enumerate(conversation_flow):
            print(f"\nTurn {i+1}: {query}")
            result = self.rag_chatbot.process_query(query)
            
            if result['success']:
                print(f"✅ Response generated")
                # Check if memory is being maintained
                if i > 0:
                    summary = self.rag_chatbot.get_conversation_summary()
                    if len(summary) > 50:
                        print(f"✅ Conversation memory active (summary: {summary[:100]}...)")
            else:
                print(f"❌ Response failed: {result['answer']}")
                return False
        
        # Test memory summary
        final_summary = self.rag_chatbot.get_conversation_summary()
        if "data scientist" in final_summary.lower():
            print(f"✅ Conversation context maintained in memory")
        else:
            print(f"❌ Conversation context not properly maintained")
            return False
        
        print("✅ Conversation memory test passed\n")
        return True
    
    def test_performance_benchmark(self):
        """Test performance benchmarks"""
        print("=== Testing Performance Benchmarks ===")
        
        import time
        
        test_queries = [
            "Python developer salary",
            "CV improvement tips",
            "Data science skills",
            "Company interview process"
        ]
        
        total_time = 0
        successful_queries = 0
        
        for query in test_queries:
            start_time = time.time()
            
            try:
                result = self.rag_chatbot.process_query(query)
                end_time = time.time()
                query_time = end_time - start_time
                
                if result['success']:
                    successful_queries += 1
                    total_time += query_time
                    print(f"✅ Query '{query}' processed in {query_time:.2f}s")
                else:
                    print(f"❌ Query '{query}' failed")
            except Exception as e:
                print(f"❌ Query '{query}' errored: {e}")
        
        if successful_queries > 0:
            avg_time = total_time / successful_queries
            print(f"\nPerformance Summary:")
            print(f"- Successful queries: {successful_queries}/{len(test_queries)}")
            print(f"- Average response time: {avg_time:.2f}s")
            print(f"- Total processing time: {total_time:.2f}s")
            
            if avg_time < 5.0:  # Reasonable threshold for RAG system
                print("✅ Performance benchmark passed")
                return True
            else:
                print("⚠️  Performance slower than expected")
                return False
        else:
            print("❌ No queries processed successfully")
            return False
    
    def run_all_tests(self):
        """Run all test suites"""
        print("🚀 Starting Comprehensive RAG System Tests")
        print("=" * 50)
        
        test_results = []
        
        # Run individual tests
        tests = [
            ("Vector Store Initialization", self.test_vector_store_initialization),
            ("Search Functionality", self.test_search_functionality),
            ("RAG Chain Processing", self.test_rag_chain_processing),
            ("Enhanced Function Calling", self.test_enhanced_function_calling),
            ("Conversation Memory", self.test_conversation_memory),
            ("Performance Benchmark", self.test_performance_benchmark)
        ]
        
        for test_name, test_func in tests:
            try:
                result = test_func()
                test_results.append((test_name, result))
            except Exception as e:
                print(f"❌ {test_name} failed with error: {e}")
                test_results.append((test_name, False))
        
        # Print summary
        print("\n" + "=" * 50)
        print("📊 TEST SUMMARY")
        print("=" * 50)
        
        passed = 0
        for test_name, result in test_results:
            status = "✅ PASSED" if result else "❌ FAILED"
            print(f"{test_name}: {status}")
            if result:
                passed += 1
        
        print(f"\nOverall: {passed}/{len(test_results)} tests passed")
        
        if passed == len(test_results):
            print("🎉 ALL TESTS PASSED! RAG system is working correctly.")
        else:
            print("⚠️  Some tests failed. Please check the implementation.")
        
        return all(result for _, result in test_results)


class ConversationExamples:
    """Showcase realistic conversation examples"""
    
    def __init__(self):
        self.rag_chatbot = create_rag_chatbot()
    
    def showcase_cv_improvement_conversation(self):
        """Showcase CV improvement conversation"""
        print("\n" + "=" * 60)
        print("💼 CV IMPROVEMENT CONVERSATION EXAMPLE")
        print("=" * 60)
        
        conversation = [
            "Tôi muốn cải thiện CV để ứng tuyển vị trí backend developer",
            "Tôi có kinh nghiệm với Python và Django được 2 năm",
            "Làm thế nào để làm nổi bật kinh nghiệm của tôi?",
            "Có CV template nào phù hợp không?"
        ]
        
        for query in conversation:
            print(f"\n👤 User: {query}")
            result = self.rag_chatbot.process_query(query)
            print(f"🤖 Assistant: {result['answer'][:300]}...")
            print(f"   [Query Type: {result['query_type']}, Sources: {len(result['sources'])}]")
    
    def showcase_salary_research_conversation(self):
        """Showcase salary research conversation"""
        print("\n" + "=" * 60)
        print("💰 SALARY RESEARCH CONVERSATION EXAMPLE")
        print("=" * 60)
        
        conversation = [
            "Lương của full-stack developer tại Việt Nam là bao nhiêu?",
            "So sánh lương giữa junior và senior developer",
            "Công ty nào trả lương cao nhất cho developer?",
            "Phúc lợi thường bao gồm những gì?"
        ]
        
        for query in conversation:
            print(f"\n👤 User: {query}")
            result = self.rag_chatbot.process_query(query)
            print(f"🤖 Assistant: {result['answer'][:300]}...")
            print(f"   [Query Type: {result['query_type']}, Sources: {len(result['sources'])}]")
    
    def showcase_skill_development_conversation(self):
        """Showcase skill development conversation"""
        print("\n" + "=" * 60)
        print("🎯 SKILL DEVELOPMENT CONVERSATION EXAMPLE")
        print("=" * 60)
        
        conversation = [
            "Tôi muốn chuyển sang làm data scientist",
            "Hiện tại tôi biết Python và SQL cơ bản",
            "Cần học thêm những kỹ năng gì?",
            "Lộ trình học trong 6 tháng như thế nào?",
            "Có khóa học nào bạn đề xuất không?"
        ]
        
        for query in conversation:
            print(f"\n👤 User: {query}")
            result = self.rag_chatbot.process_query(query)
            print(f"🤖 Assistant: {result['answer'][:300]}...")
            print(f"   [Query Type: {result['query_type']}, Sources: {len(result['sources'])}]")
    
    def showcase_company_research_conversation(self):
        """Showcase company research conversation"""
        print("\n" + "=" * 60)
        print("🏢 COMPANY RESEARCH CONVERSATION EXAMPLE")
        print("=" * 60)
        
        conversation = [
            "Tôi đang tìm hiểu về FPT Software",
            "Văn hóa công ty như thế nào?",
            "Quy trình phỏng vấn có khó không?",
            "Có nên làm việc ở startup hay công ty lớn?",
            "So sánh FPT Software và TMA Solutions"
        ]
        
        for query in conversation:
            print(f"\n👤 User: {query}")
            result = self.rag_chatbot.process_query(query)
            print(f"🤖 Assistant: {result['answer'][:300]}...")
            print(f"   [Query Type: {result['query_type']}, Sources: {len(result['sources'])}]")
    
    def run_all_examples(self):
        """Run all conversation examples"""
        print("🎭 SHOWCASING REALISTIC CONVERSATION EXAMPLES")
        print("=" * 60)
        
        examples = [
            self.showcase_cv_improvement_conversation,
            self.showcase_salary_research_conversation,
            self.showcase_skill_development_conversation,
            self.showcase_company_research_conversation
        ]
        
        for example_func in examples:
            example_func()
        
        print("\n" + "=" * 60)
        print("🎉 CONVERSATION EXAMPLES COMPLETED")
        print("These examples demonstrate the RAG system's ability to:")
        print("- Provide context-aware responses")
        print("- Maintain conversation memory")
        print("- Leverage domain-specific knowledge")
        print("- Offer personalized recommendations")
        print("=" * 60)


if __name__ == "__main__":
    # Run comprehensive tests
    test_suite = RAGTestSuite()
    test_success = test_suite.run_all_tests()
    
    if test_success:
        # Showcase conversation examples
        conversation_examples = ConversationExamples()
        conversation_examples.run_all_examples()
        
        print("\n🎊 RAG SYSTEM UPGRADE SUCCESSFUL!")
        print("The chatbot has been successfully upgraded with:")
        print("- FAISS vector store for fast semantic search")
        print("- Langchain chains for intelligent response generation")
        print("- Enhanced function calling with RAG integration")
        print("- Conversation memory and context awareness")
        print("- Comprehensive test coverage and examples")
    else:
        print("\n⚠️  Some tests failed. Please check the implementation.")
