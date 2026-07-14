import streamlit as st
from utils.helpers import check_auth_redirect, inject_custom_css, sanitize_input
from utils.ai import query_ai_assistant

# Redirect unauthorized sessions
check_auth_redirect()
inject_custom_css()

# Header layout
st.markdown("<h1 style='color: #ffffff; margin-bottom: 5px; background: linear-gradient(45deg, #ffffff, #45f3ff, #8338ec); -webkit-background-clip: text; -webkit-text-fill-color: transparent;'>🎓 Campus AI Assistant</h1>", unsafe_allow_html=True)
st.markdown("<p style='color: #a0aec0; margin-bottom: 25px;'>Ask me questions about college schedules, timetables, exams, events, or general inquiries. Powered by smart database fallbacks.</p>", unsafe_allow_html=True)

# Initialize chatbot conversation logs
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# Reset chat function
def clear_chat():
    st.session_state.chat_history = []
    st.toast("🧹 Chat history cleared!")

# Display a button to clear conversation in sidebar / top right
col_hdr, col_reset = st.columns([5, 1])
with col_reset:
    if st.button("Clear Chat", key="clear_chat_history_btn", type="secondary"):
        clear_chat()

# Welcome interface if logs are blank
if not st.session_state.chat_history:
    st.markdown("""
    <div class="glass-card" style="margin-bottom: 20px;">
        <h3 style="margin-top: 0; color: #45f3ff;">👋 Hello! I am the Smart Campus AI.</h3>
        <p style="color: #cbd5e0;">I am connected directly to your university database. Here are some things you can ask me:</p>
        <ul>
            <li><strong>"What notices or announcements are posted?"</strong></li>
            <li><strong>"What is the class schedule for the week?"</strong></li>
            <li><strong>"Tell me about upcoming campus events or seminars."</strong></li>
            <li><strong>"Who teaches Artificial Intelligence and where is their office?"</strong></li>
        </ul>
        <p style="font-size: 13px; color: #a0aec0; margin-bottom: 0;"><em>Tip: Click any of the quick suggestions below or type your question in the input bar at the bottom.</em></p>
    </div>
    """, unsafe_allow_html=True)
    
    # Quick suggestion pill buttons
    col_s1, col_s2, col_s3 = st.columns(3)
    
    with col_s1:
        if st.button("📢 Current Announcements", key="suggest_1", use_container_width=True):
            st.session_state.chat_history.append({"role": "user", "content": "What notices are posted?"})
            with st.spinner("🤖 Consulting campus records..."):
                response = query_ai_assistant("What notices are posted?", st.session_state.chat_history[:-1])
                st.session_state.chat_history.append({"role": "assistant", "content": response})
            st.rerun()
            
    with col_s2:
        if st.button("🗓️ Timetable / Schedules", key="suggest_2", use_container_width=True):
            st.session_state.chat_history.append({"role": "user", "content": "Show me the class timetable schedule"})
            with st.spinner("🤖 Consulting campus records..."):
                response = query_ai_assistant("Show me the class timetable schedule", st.session_state.chat_history[:-1])
                st.session_state.chat_history.append({"role": "assistant", "content": response})
            st.rerun()
            
    with col_s3:
        if st.button("🧑‍🏫 Faculty Directories", key="suggest_3", use_container_width=True):
            st.session_state.chat_history.append({"role": "user", "content": "Who are the professors and where are their offices?"})
            with st.spinner("🤖 Consulting campus records..."):
                response = query_ai_assistant("Who are the professors and where are their offices?", st.session_state.chat_history[:-1])
                st.session_state.chat_history.append({"role": "assistant", "content": response})
            st.rerun()

# Render past message logs
for message in st.session_state.chat_history:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Capture new input query
if user_query := st.chat_input("Ask a question about the campus..."):
    # Sanitize input
    cleaned_query = sanitize_input(user_query)
    
    if cleaned_query:
        # Display user input immediately
        with st.chat_message("user"):
            st.markdown(cleaned_query)
            
        # Append to log
        st.session_state.chat_history.append({"role": "user", "content": cleaned_query})
        
        # Query LLM Fallback Chain
        with st.chat_message("assistant"):
            with st.spinner("Analyzing campus files..."):
                try:
                    response_text = query_ai_assistant(cleaned_query, st.session_state.chat_history[:-1])
                except Exception as ex:
                    response_text = f"⚠️ LLM provider error: {str(ex)}. Please verify your API key configurations."
                st.markdown(response_text)
                
        # Append response to log
        st.session_state.chat_history.append({"role": "assistant", "content": response_text})
