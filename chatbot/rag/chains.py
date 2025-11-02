import os
from typing import List, Dict, Any, Optional
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from langchain_core.documents import Document
from .vector_store import RAGVectorStore


class RAGChainManager:
    """Simplified RAG chain manager without memory for Langchain 1.x"""
    
    def __init__(self, vector_store: RAGVectorStore):
        self.vector_store = vector_store
        self.llm = ChatOpenAI(
            model=os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
            openai_api_key=os.getenv("OPENAI_API_KEY"),
            openai_api_base=os.getenv("OPENAI_BASE_URL", "https://aiportalapi.stu-platform.live/jpe"),
            temperature=0.7,
            max_tokens=1000
        )
        
        # Simple conversation history storage
        self.conversation_history = []
        
        # Define prompt template
        self.prompt_template = self._create_prompt_template()
    
    def _create_prompt_template(self) -> ChatPromptTemplate:
        """Create a general prompt template for RAG"""
        return ChatPromptTemplate.from_template("""
Bạn là chuyên gia tư vấn CV và sự nghiệp trong ngành CNTT tại Việt Nam. 
Sử dụng thông tin từ cơ sở dữ liệu dưới đây để đưa ra lời khuyên chính xác và hữu ích.

Thông tin từ cơ sở dữ liệu:
{context}

Lịch sử trò chuyện:
{chat_history}

Câu hỏi: {question}

Hãy trả lời bằng tiếng Việt với các yêu cầu sau:
1. Sử dụng thông tin từ cơ sở dữ liệu để hỗ trợ câu trả lời
2. Đưa ra lời khuyên cụ thể, thực tế
3. Nếu có số liệu thống kê, hãy đề cập đến chúng
4. Đề xuất các bước hành động cụ thể
5. Giữ thái độ thân thiện và chuyên nghiệp

Trả lời:
""")
    
    def classify_query_type(self, query: str) -> str:
        """Classify the query to determine search strategy"""
        query_lower = query.lower()
        
        # Salary and market queries
        salary_keywords = ["lương", "salary", "thu nhập", "mức lương", "bao nhiêu tiền", "thị trường", "trend"]
        if any(keyword in query_lower for keyword in salary_keywords):
            return "salary"
        
        # Skill development queries
        skill_keywords = ["kỹ năng", "skill", "học gì", "phát triển", "cần học", "công nghệ", "technology"]
        if any(keyword in query_lower for keyword in skill_keywords):
            return "skills"
        
        # Company and interview queries
        company_keywords = ["công ty", "company", "phỏng vấn", "interview", "tuyển dụng", "hiring", "văn hóa"]
        if any(keyword in query_lower for keyword in company_keywords):
            return "company"
        
        # Default to CV and career advice
        return "cv_career"
    
    def process_query(self, query: str, user_context: Dict[str, Any] = None) -> Dict[str, Any]:
        """Process a user query using RAG"""
        # Classify query type
        query_type = self.classify_query_type(query)
        
        # Add user context to query if available
        enhanced_query = query
        if user_context:
            context_info = self._build_context_info(user_context)
            enhanced_query = f"{query}\n\nThông tin người dùng: {context_info}"
        
        try:
            # Retrieve relevant documents
            retrieved_docs = self.vector_store.hybrid_search(enhanced_query, k=5)
            
            # Build context from retrieved documents
            context = self._build_context_from_docs(retrieved_docs)
            
            # Format chat history
            formatted_history = self._format_chat_history()
            
            # Generate response using LLM
            response = self.llm.invoke(
                self.prompt_template.format(
                    context=context,
                    chat_history=formatted_history,
                    question=enhanced_query
                )
            )
            
            # Save to conversation history
            self.conversation_history.append({"role": "user", "content": enhanced_query})
            self.conversation_history.append({"role": "assistant", "content": response.content})
            
            # Keep only last 10 exchanges
            if len(self.conversation_history) > 20:
                self.conversation_history = self.conversation_history[-20:]
            
            # Extract source information
            source_info = self._extract_source_info(retrieved_docs)
            
            return {
                "answer": response.content,
                "query_type": query_type,
                "sources": source_info,
                "success": True
            }
            
        except Exception as e:
            return {
                "answer": f"Xin lỗi, có lỗi xảy ra khi xử lý câu hỏi: {str(e)}",
                "query_type": query_type,
                "sources": [],
                "success": False
            }
    
    def _build_context_from_docs(self, documents: List[Document]) -> str:
        """Build context string from retrieved documents"""
        context_parts = []
        for i, doc in enumerate(documents):
            doc_type = doc.metadata.get("type", "unknown")
            source_info = f"[{doc_type.upper()}] "
            
            if doc_type == "cv":
                source_info += f"CV của {doc.metadata.get('full_name', 'Unknown')}"
            elif doc_type == "job_description":
                source_info += f"JD: {doc.metadata.get('position', 'Unknown')} tại {doc.metadata.get('company', 'Unknown')}"
            elif doc_type == "career_guide":
                source_info += f"Hướng dẫn: {doc.metadata.get('title', 'Unknown')}"
            elif doc_type == "company_profile":
                source_info += f"Công ty: {doc.metadata.get('company_name', 'Unknown')}"
            elif doc_type == "market_trend":
                source_info += f"Xu hướng: {doc.metadata.get('title', 'Unknown')}"
            
            context_parts.append(f"{source_info}\n{doc.page_content}")
        
        return "\n\n".join(context_parts)
    
    def _format_chat_history(self) -> str:
        """Format chat history for prompt"""
        if not self.conversation_history:
            return "Chưa có lịch sử trò chuyện."
        
        formatted = []
        for message in self.conversation_history[-10:]:  # Last 10 messages
            role = "Người dùng" if message["role"] == "user" else "Trợ lý"
            formatted.append(f"{role}: {message['content']}")
        
        return "\n".join(formatted)
    
    def _build_context_info(self, user_context: Dict[str, Any]) -> str:
        """Build user context information string"""
        context_parts = []
        
        if user_context.get("full_name"):
            context_parts.append(f"Tên: {user_context['full_name']}")
        
        if user_context.get("skills"):
            context_parts.append(f"Kỹ năng: {', '.join(user_context['skills'])}")
        
        if user_context.get("experience_level"):
            context_parts.append(f"Kinh nghiệm: {user_context['experience_level']}")
        
        if user_context.get("industry"):
            context_parts.append(f"Ngành: {user_context['industry']}")
        
        if user_context.get("jd_text"):
            jd_preview = user_context['jd_text'][:200] + "..." if len(user_context['jd_text']) > 200 else user_context['jd_text']
            context_parts.append(f"JD: {jd_preview}")
        
        return "; ".join(context_parts)
    
    def _extract_source_info(self, source_documents: List[Document]) -> List[Dict[str, str]]:
        """Extract source information from retrieved documents"""
        sources = []
        
        for doc in source_documents:
            source_info = {
                "type": doc.metadata.get("type", "unknown"),
                "content_preview": doc.page_content[:150] + "..." if len(doc.page_content) > 150 else doc.page_content
            }
            
            # Add specific metadata based on document type
            doc_type = doc.metadata.get("type", "")
            if doc_type == "cv":
                source_info["title"] = f"CV của {doc.metadata.get('full_name', 'Unknown')}"
                source_info["industry"] = doc.metadata.get("industry", "")
            elif doc_type == "job_description":
                source_info["title"] = f"JD: {doc.metadata.get('position', 'Unknown')} tại {doc.metadata.get('company', 'Unknown')}"
                source_info["company"] = doc.metadata.get("company", "")
            elif doc_type == "career_guide":
                source_info["title"] = doc.metadata.get("title", "Career Guide")
                source_info["category"] = doc.metadata.get("category", "")
            elif doc_type == "company_profile":
                source_info["title"] = f"Company: {doc.metadata.get('company_name', 'Unknown')}"
                source_info["industry"] = doc.metadata.get("industry", "")
            elif doc_type == "market_trend":
                source_info["title"] = doc.metadata.get("title", "Market Trend")
                source_info["source"] = doc.metadata.get("source", "")
            
            sources.append(source_info)
        
        return sources
    
    def clear_memory(self):
        """Clear conversation memory"""
        self.conversation_history = []
    
    def get_conversation_summary(self) -> str:
        """Get a summary of the current conversation"""
        if not self.conversation_history:
            return "Chưa có lịch sử trò chuyện."
        
        summary_parts = []
        for message in self.conversation_history[-6:]:  # Last 3 exchanges
            role = "Người dùng" if message["role"] == "user" else "Trợ lý"
            summary_parts.append(f"{role}: {message['content'][:100]}...")
        
        return " | ".join(summary_parts)


def create_rag_chatbot():
    """Factory function to create a complete RAG chatbot"""
    vector_store = RAGVectorStore()
    vector_store.load_vector_stores()
    
    if all(store is None for store in vector_store.vector_stores.values()):
        print("Initializing RAG system with mock data...")
        documents = vector_store.load_mock_data()
        vector_store.build_vector_stores(documents)
    
    chain_manager = RAGChainManager(vector_store)
    return chain_manager


if __name__ == "__main__":
    # Test the RAG chain manager
    chatbot = create_rag_chatbot()
    
    test_queries = [
        "Lương của lập trình viên Python tại Việt Nam là bao nhiêu?",
        "Làm thế nào để cải thiện CV cho vị trí backend developer?",
        "Kỹ năng nào cần thiết cho data scientist?",
        "Quy trình phỏng vấn tại FPT Software như thế nào?"
    ]
    
    for query in test_queries:
        print(f"\n{'='*50}")
        print(f"Query: {query}")
        result = chatbot.process_query(query)
        print(f"Query Type: {result['query_type']}")
        print(f"Answer: {result['answer']}")
        print(f"Sources: {len(result['sources'])} documents")
        for i, source in enumerate(result['sources']):
            print(f"  Source {i+1}: {source['title']} ({source['type']})")
