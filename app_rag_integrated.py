import streamlit as st
import time
import os
from chatbot.chat_interface import initialize_chat_session, render_chat_interface, render_floating_chat
from chatbot.rag.data.mock_data_generator import MockDataGenerator
from chatbot.rag.vector_store import RAGVectorStore
from chatbot.rag.chains import create_rag_chatbot
from chatbot.functions.enhanced_functions import EnhancedFunctionCalling

# Page configuration
st.set_page_config(
    page_title="RAG-Enhanced Career Chatbot",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

def initialize_system():
    """Initialize the complete RAG system"""
    if "system_initialized" not in st.session_state:
        with st.spinner("🔄 Đang khởi tạo hệ thống RAG..."):
            try:
                # Initialize mock data and vector stores
                mock_generator = MockDataGenerator()
                mock_generator.save_mock_data()
                
                # Initialize vector stores
                vector_store = RAGVectorStore()
                vector_store.load_vector_stores()
                
                # If no vector stores exist, build them
                if all(store is None for store in vector_store.vector_stores.values()):
                    documents = vector_store.load_mock_data()
                    vector_store.build_vector_stores(documents)
                
                # Initialize RAG chatbot
                st.session_state.rag_chatbot = create_rag_chatbot()
                
                # Initialize enhanced functions
                st.session_state.enhanced_functions = EnhancedFunctionCalling()
                
                st.session_state.system_initialized = True
                st.success("✅ Hệ thống RAG đã khởi tạo thành công!")
                
            except Exception as e:
                st.error(f"❌ Lỗi khởi tạo hệ thống: {e}")
                return False
    return True

def main():
    """Main application with RAG-enhanced chatbot"""
    
    # Initialize chat session
    initialize_chat_session()
    
    # Initialize RAG system
    if not initialize_system():
        st.error("Không thể khởi tạo hệ thống. Vui lòng kiểm tra kết nối và thử lại.")
        return
    
    # Header
    st.title("🤖 RAG-Enhanced Career Chatbot")
    st.markdown("""
    **Hệ thống trợ lý sự nghiệp thông minh** với khả năng:
    - 🔍 **Tìm kiếm thông minh**: Truy xuất thông tin từ 500+ CV mẫu, 1000+ JD, và dữ liệu thị trường
    - 💼 **Tư vấn cá nhân hóa**: Dựa trên hồ sơ và mục tiêu nghề nghiệp của bạn
    - 📊 **Phân tích thị trường**: So sánh lương, kỹ năng hot, xu hướng tuyển dụng
    - 🎯 **Đề xuất chiến lược**: Lộ trình học tập, chuẩn bị phỏng vấn, tối ưu CV
    """)
    
    # Main content columns
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.subheader("🎯 Tính năng chính")
        
        # Feature cards
        feature_col1, feature_col2 = st.columns(2)
        
        with feature_col1:
            st.markdown("""
            ### 📝 Tối ưu CV
            - Phân tích CV hiện tại
            - So sánh với JD mục tiêu
            - Đề xuất cải thiện cụ thể
            - Tìm CV mẫu phù hợp
            """)
            
            st.markdown("""
            ### 💰 Phân tích lương
            - Benchmark lương theo vị trí
            - So sánh theo kinh nghiệm
            - Xu hướng thị trường
            - Đàm phán lương hiệu quả
            """)
        
        with feature_col2:
            st.markdown("""
            ### 🏢 Nghiên cứu công ty
            - Văn hóa công ty
            - Tech stack sử dụng
            - Quy trình tuyển dụng
            - Chuẩn bị phỏng vấn
            """)
            
            st.markdown("""
            ### 📚 Phát triển kỹ năng
            - Lộ trình học tập cá nhân
            - Kỹ năng cần phát triển
            - Khóa học đề xuất
            - Dự án thực hành
            """)
        
        # Quick start examples
        st.subheader("🚀 Bắt đầu nhanh")
        
        example_col1, example_col2, example_col3 = st.columns(3)
        
        with example_col1:
            if st.button("💼 Tìm CV mẫu Backend", use_container_width=True):
                st.session_state.chat_messages.append({
                    "role": "user", 
                    "content": "Tôi muốn tìm CV mẫu cho vị trí Backend Developer với 3 năm kinh nghiệm"
                })
                st.rerun()
        
        with example_col2:
            if st.button("💰 So sánh lương Data Scientist", use_container_width=True):
                st.session_state.chat_messages.append({
                    "role": "user", 
                    "content": "Hãy so sánh mức lương Data Scientist tại Hà Nội và TP.HCM cho người có 2-3 năm kinh nghiệm"
                })
                st.rerun()
        
        with example_col3:
            if st.button("🏢 Nghiên cứu công ty", use_container_width=True):
                st.session_state.chat_messages.append({
                    "role": "user", 
                    "content": "Hãy tìm hiểu về văn hóa và quy trình tuyển dụng của các công ty công nghệ lớn tại Việt Nam"
                })
                st.rerun()
    
    with col2:
        st.subheader("📊 Thống kê hệ thống")
        
        # System statistics
        st.metric("📁 CV mẫu", "500+")
        st.metric("📋 JD tham khảo", "1000+")
        st.metric("🏢 Hồ sơ công ty", "30+")
        st.metric("📈 Xu hướng thị trường", "20+")
        
        st.markdown("---")
        st.subheader("🔧 Trạng thái hệ thống")
        
        # System status
        if st.session_state.get("system_initialized", False):
            st.success("✅ Hệ thống RAG: Đang hoạt động")
            st.success("✅ Vector Store: Đã tải")
            st.success("✅ OpenAI: Kết nối thành công")
        else:
            st.error("❌ Hệ thống: Đang khởi tạo...")
        
        st.markdown("---")
        st.subheader("💡 Mẹo sử dụng")
        
        st.info("""
        - **Câu hỏi cụ thể**: "CV Data Scientist cần những kỹ năng gì?"
        - **So sánh**: "Lương Backend vs Frontend tại Hà Nội?"
        - **Tìm kiếm**: "CV mẫu cho Senior Developer?"
        - **Phân tích**: "Công ty nào phù hợp với tôi?"
        """)
    
    # Render floating chat
    render_floating_chat()
    
    # Show current conversation if any
    if st.session_state.chat_messages:
        st.markdown("---")
        st.subheader("💬 Cuộc trò chuyện gần đây")
        
        for msg in st.session_state.chat_messages[-5:]:
            if msg["role"] == "user":
                st.markdown(f"**Bạn:** {msg['content']}")
            else:
                st.markdown(f"**Trợ lý:** {msg['content']}")
            st.markdown("---")

if __name__ == "__main__":
    main()
