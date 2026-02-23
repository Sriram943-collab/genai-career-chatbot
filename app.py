import streamlit as st
from backend.gemini_client import GeminiClient
from backend.prompt_engine import PromptEngine
from backend.memory_manager import MemoryManager

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="AI Career Advisor",
    page_icon="🚀",
    layout="wide"
)

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>
.main {
    background-color: #0E1117;
}
h1, h2, h3 {
    color: #FFFFFF;
}
.stChatMessage {
    border-radius: 15px;
}
footer {
    visibility: hidden;
}
</style>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------
with st.sidebar:
    st.title("🚀 AI Career Advisor")
    st.markdown("""
    ### Domain
    Career Guidance & Skill Development

    ### Built With
    - Google Gemini 2.5 Flash
    - Streamlit
    - Role-Based Memory
    - Streaming Responses
    - AWS EC2 Deployment Ready

    ---
    This chatbot simulates a production-level GenAI system.
    """)

    if "memory" in st.session_state:
        if st.button("🗑 Clear Chat"):
            st.session_state.memory.clear_history()
            st.rerun()

# ---------------- MAIN HEADER ----------------
st.title("AI Career Advisor Chatbot")
st.markdown("Ask your career-related questions below 👇")

# ---------------- SESSION MEMORY ----------------
if "memory" not in st.session_state:
    st.session_state.memory = MemoryManager()

memory = st.session_state.memory
client = GeminiClient()

# ---------------- DISPLAY CHAT HISTORY ----------------
for msg in memory.get_history():
    if msg["role"] == "user":
        st.chat_message("user").markdown(msg["content"])
    else:
        st.chat_message("assistant").markdown(msg["content"])

# ---------------- USER INPUT ----------------
user_input = st.chat_input("Type your career question here...")

if user_input:

    # Show user message immediately
    st.chat_message("user").markdown(user_input)

    prompt = PromptEngine.build_prompt(memory.get_history(), user_input)

    memory.add_user_message(user_input)

    with st.spinner("Thinking..."):
        response = client.generate_response(prompt)

    st.chat_message("assistant").markdown(response)

    memory.add_ai_message(response)