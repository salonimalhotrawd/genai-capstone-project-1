import warnings
import streamlit as st
from llm_provider import run_llm

warnings.filterwarnings("ignore")

st.set_page_config(
    page_title="Multi LLM Chatbot",
    page_icon="🤖",
    layout="centered",
)

st.title("🤖 Multi LLM Chatbot")

# Initialize conversation if history is empty
if "history" not in st.session_state:
    st.session_state["history"] = [
        {
            "role": "assistant",
            "content": "👋 Hello! I'm your AI assistant. How can I help you today?",
        }
    ]

# Sidebar
with st.sidebar:
    st.title("⚙️ Settings")

    if st.button("🗑️ Clear Conversation", use_container_width=True):
        st.session_state["history"] = [
            {
                "role": "assistant",
                "content": "👋 Hello! I'm your AI assistant. How can I help you today?",
            }
        ]
        st.rerun()

# Display chat history
for message in st.session_state["history"]:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User input
prompt = st.chat_input("Ask me anything...")

if prompt:
    # Show user message
    st.session_state["history"].append({"role": "user", "content": prompt})

    with st.chat_message("user"):
        st.markdown(prompt)

    # Generate response
    with st.chat_message("assistant"):
        with st.spinner("Loading..."):
            reply = run_llm(st.session_state["history"])
            st.markdown(reply)

    # Save response
    st.session_state["history"].append({"role": "assistant", "content": reply})
