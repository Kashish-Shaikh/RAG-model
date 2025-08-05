import streamlit as st
import time

# Configure page
st.set_page_config(
    page_title="RAG Query System",
    page_icon="🔍",
    layout="wide"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        text-align: center;
        padding: 1rem 0;
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        color: white;
        border-radius: 10px;
        margin-bottom: 2rem;
    }
    
    .query-box {
        background-color: #f8f9fa;
        padding: 1.5rem;
        border-radius: 10px;
        border-left: 4px solid #667eea;
        margin: 1rem 0;
    }
    
    .result-box {
        background-color: #e8f5e8;
        padding: 1.5rem;
        border-radius: 10px;
        border-left: 4px solid #28a745;
        margin: 1rem 0;
    }
    
    .retrieved-docs {
        background-color: #fff3cd;
        padding: 1rem;
        border-radius: 8px;
        border-left: 3px solid #ffc107;
        margin: 0.5rem 0;
    }
    
    .doc-item {
        background-color: white;
        padding: 0.8rem;
        margin: 0.5rem 0;
        border-radius: 5px;
        border: 1px solid #dee2e6;
    }
</style>
""", unsafe_allow_html=True)

# Header
st.markdown("""
<div class="main-header">
    <h1>🔍 RAG Query System</h1>
    <p>Retrieval-Augmented Generation with Document Search</p>
</div>
""", unsafe_allow_html=True)

# Initialize session state
if 'query_history' not in st.session_state:
    st.session_state.query_history = []

if 'current_query' not in st.session_state:
    st.session_state.current_query = ""

if 'retrieved_docs' not in st.session_state:
    st.session_state.retrieved_docs = []

if 'generated_answer' not in st.session_state:
    st.session_state.generated_answer = ""

# Main layout
col1, col2 = st.columns([2, 1])

with col1:
    st.markdown("### 📝 Enter Your Query")
    
    # Query input
    user_query = st.text_area(
        "What would you like to know?",
        height=100,
        placeholder="Enter your question here... (e.g., 'Where is the Eiffel Tower?')",
        key="query_input"
    )
    
    # Search button
    col_btn1, col_btn2, col_btn3 = st.columns([1, 1, 2])
    
    with col_btn1:
        search_clicked = st.button("🔍 Search", type="primary", use_container_width=True)
    
    with col_btn2:
        clear_clicked = st.button("🗑️ Clear", use_container_width=True)
    
    # Process search
    if search_clicked and user_query.strip():
        with st.spinner("Processing your query..."):
            # Simulate processing time
            time.sleep(1)
            
            # TODO: Replace this section with your RAG code integration
            # This is where you would call your RAG functions
            
            # Placeholder for retrieved documents (replace with your RAG retrieval)
            st.session_state.retrieved_docs = [
                "The Eiffel Tower is located in Paris, France.",
                "Python is a programming language."
            ]
            
            # Placeholder for generated answer (replace with your RAG generation)
            st.session_state.generated_answer = "The Eiffel Tower is located in Paris, France."
            
            # Store in history
            st.session_state.current_query = user_query
            st.session_state.query_history.append({
                'query': user_query,
                'answer': st.session_state.generated_answer,
                'docs': st.session_state.retrieved_docs.copy(),
                'timestamp': time.strftime("%Y-%m-%d %H:%M:%S")
            })
            
            st.success("Query processed successfully!")
    
    # Clear functionality
    if clear_clicked:
        st.session_state.current_query = ""
        st.session_state.retrieved_docs = []
        st.session_state.generated_answer = ""
        st.rerun()
    
    # Display results
    if st.session_state.current_query:
        st.markdown("---")
        
        # Current query display
        st.markdown(f"""
        <div class="query-box">
            <h4>🤔 Your Query:</h4>
            <p><em>"{st.session_state.current_query}"</em></p>
        </div>
        """, unsafe_allow_html=True)
        
        # Retrieved documents
        if st.session_state.retrieved_docs:
            st.markdown("### 📚 Retrieved Documents")
            st.markdown("""
            <div class="retrieved-docs">
                <strong>🎯 Most Relevant Documents Found:</strong>
            </div>
            """, unsafe_allow_html=True)
            
            for i, doc in enumerate(st.session_state.retrieved_docs, 1):
                st.markdown(f"""
                <div class="doc-item">
                    <strong>Document {i}:</strong> {doc}
                </div>
                """, unsafe_allow_html=True)
        
        # Generated answer
        if st.session_state.generated_answer:
            st.markdown(f"""
            <div class="result-box">
                <h4>🎯 Generated Answer:</h4>
                <p><strong>{st.session_state.generated_answer}</strong></p>
            </div>
            """, unsafe_allow_html=True)

# Sidebar
with col2:
    st.markdown("### ⚙️ Settings")
    
    # Configuration options
    top_k = st.slider("Number of documents to retrieve", 1, 5, 2)
    max_length = st.slider("Max answer length", 50, 200, 100)
    
    # Model info
    st.markdown("### 🤖 Model Information")
    st.info("""
    **Embedding Model:** all-MiniLM-L6-v2
    
    **Generator:** google/flan-t5-base
    
    **Search Index:** FAISS (L2 distance)
    """)
    
    # Statistics
    if st.session_state.query_history:
        st.markdown("### 📊 Statistics")
        st.metric("Total Queries", len(st.session_state.query_history))
        st.metric("Current Session", len(st.session_state.query_history))

# Query History
if st.session_state.query_history:
    st.markdown("---")
    st.markdown("### 📜 Query History")
    
    # Show last 5 queries
    history_to_show = st.session_state.query_history[-5:]
    
    for i, item in enumerate(reversed(history_to_show)):
        with st.expander(f"Query {len(st.session_state.query_history) - i}: {item['query'][:50]}..."):
            st.write(f"**Query:** {item['query']}")
            st.write(f"**Answer:** {item['answer']}")
            st.write(f"**Time:** {item['timestamp']}")
            
            if item['docs']:
                st.write("**Retrieved Documents:**")
                for j, doc in enumerate(item['docs'], 1):
                    st.write(f"{j}. {doc}")

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #666; padding: 1rem;">
    <p>RAG System UI | Built with Streamlit 🚀</p>
</div>
""", unsafe_allow_html=True)

# Instructions for integration
st.markdown("---")
st.markdown("### 🔧 Integration Instructions")
st.code("""
# To integrate your RAG code, replace the placeholder sections with:

# 1. Import your RAG functions at the top
# 2. Replace the TODO section in the search_clicked handler with:
#    - Call your embedding function with user_query
#    - Call your retrieval function to get documents
#    - Call your generation function to get the answer
#    - Update the session state variables accordingly

# Example integration:
# retrieved_docs, generated_answer = your_rag_function(user_query, top_k, max_length)
# st.session_state.retrieved_docs = retrieved_docs
# st.session_state.generated_answer = generated_answer
""", language="python")