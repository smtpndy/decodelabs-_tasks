"""
AI Chatbot with Memory
======================
A simple Streamlit chatbot powered by Google Gemini API.
Maintains full conversation history so the AI remembers previous messages.
"""

import streamlit as st
import google.generativeai as genai
from dotenv import load_dotenv
import os

# ── Load environment variables from .env file ──────────────────────────────────
load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")

# ── Page configuration ─────────────────────────────────────────────────────────
st.set_page_config(
    page_title="AI Chatbot with Memory",
    page_icon="🤖",
    layout="centered",
)

# ── Custom CSS for a cleaner look ──────────────────────────────────────────────
st.markdown(
    """
    <style>
        /* Main container */
        .block-container {
            max-width: 750px;
            padding-top: 2rem;
        }

        /* Chat message bubbles */
        .user-msg {
            background: #1a73e8;
            color: #ffffff;
            padding: 0.75rem 1rem;
            border-radius: 18px 18px 4px 18px;
            margin: 0.4rem 0 0.4rem 3rem;
            word-wrap: break-word;
        }
        .ai-msg {
            background: #f1f3f4;
            color: #1a1a1a;
            padding: 0.75rem 1rem;
            border-radius: 18px 18px 18px 4px;
            margin: 0.4rem 3rem 0.4rem 0;
            word-wrap: break-word;
        }

        /* Role labels */
        .role-label {
            font-size: 0.72rem;
            font-weight: 600;
            letter-spacing: 0.05em;
            text-transform: uppercase;
            margin-bottom: 0.15rem;
            color: #666;
        }

        /* Input area */
        .stTextArea textarea {
            border-radius: 12px;
            font-size: 0.95rem;
        }

        /* Divider */
        hr { margin: 0.5rem 0; }

        /* Hide default Streamlit footer */
        footer {visibility: hidden;}
    </style>
    """,
    unsafe_allow_html=True,
)

# ── Validate API key before doing anything else ───────────────────────────────
if not API_KEY:
    st.error(
        "⚠️ **GEMINI_API_KEY not found.**\n\n"
        "Please create a `.env` file and add your key:\n"
        "```\nGEMINI_API_KEY=your_api_key_here\n```"
    )
    st.stop()

# ── Configure the Gemini client ───────────────────────────────────────────────
genai.configure(api_key=API_KEY)
MODEL_NAME = "gemini-1.5-flash"  # Fast, cost-effective model — change if needed

# ── Initialise session state ──────────────────────────────────────────────────
# st.session_state persists data across re-runs within the same browser session.
if "chat_history" not in st.session_state:
    # Each entry is a dict: {"role": "user" | "model", "parts": [{"text": "..."}]}
    # This is the native Gemini API format for multi-turn conversation.
    st.session_state.chat_history = []

# ── Helper: send message to Gemini with full history ─────────────────────────
def get_gemini_response(history: list) -> str:
    """
    Send the full conversation history to Gemini and return the AI's reply.

    Args:
        history: List of message dicts in Gemini format.

    Returns:
        The AI's response text, or an error message string.
    """
    try:
        model = genai.GenerativeModel(MODEL_NAME)
        # Start a chat session with all previous messages as history
        chat = model.start_chat(history=history[:-1])  # history minus the latest user msg
        # Send the latest user message
        latest_user_text = history[-1]["parts"][0]["text"]
        response = chat.send_message(latest_user_text)
        return response.text

    except genai.types.generation_types.BlockedPromptException:
        return "⚠️ Your message was blocked by the safety filter. Please rephrase."
    except Exception as e:
        return f"❌ API Error: {str(e)}"


# ── Helper: render the full chat history ─────────────────────────────────────
def render_chat():
    """Display all messages stored in session state as styled bubbles."""
    for message in st.session_state.chat_history:
        role = message["role"]
        text = message["parts"][0]["text"]

        if role == "user":
            st.markdown(f'<p class="role-label" style="text-align:right;">You</p>', unsafe_allow_html=True)
            st.markdown(f'<div class="user-msg">{text}</div>', unsafe_allow_html=True)
        else:
            st.markdown(f'<p class="role-label">🤖 Gemini</p>', unsafe_allow_html=True)
            st.markdown(f'<div class="ai-msg">{text}</div>', unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
#  UI Layout
# ══════════════════════════════════════════════════════════════════════════════

# ── Header ────────────────────────────────────────────────────────────────────
st.title("🤖 AI Chatbot with Memory")
st.caption(
    "Powered by **Google Gemini** · Remembers your full conversation · Built with Streamlit"
)
st.divider()

# ── Chat history display area ─────────────────────────────────────────────────
render_chat()

# ── Empty-state hint ──────────────────────────────────────────────────────────
if not st.session_state.chat_history:
    st.info("👋 Say hello to get started! I'll remember everything we discuss.")

st.divider()

# ── Input form (using st.form so Enter key or button both submit) ─────────────
with st.form(key="chat_form", clear_on_submit=True):
    user_input = st.text_area(
        label="Your message",
        placeholder="Type your message here…",
        height=100,
        key="user_input",
        label_visibility="collapsed",
    )

    col1, col2 = st.columns([5, 1])
    with col1:
        send_clicked = st.form_submit_button("📨 Send", use_container_width=True)
    with col2:
        clear_clicked = st.form_submit_button("🗑️ Clear", use_container_width=True)

# ── Handle Clear button ────────────────────────────────────────────────────────
if clear_clicked:
    st.session_state.chat_history = []
    st.rerun()

# ── Handle Send button ────────────────────────────────────────────────────────
if send_clicked:
    # Validate: do not allow empty messages
    if not user_input or not user_input.strip():
        st.warning("⚠️ Please type a message before sending.")
    else:
        # 1. Append the user's message to history in Gemini format
        st.session_state.chat_history.append(
            {"role": "user", "parts": [{"text": user_input.strip()}]}
        )

        # 2. Call Gemini with the full history and show a spinner while waiting
        with st.spinner("Gemini is thinking…"):
            ai_response = get_gemini_response(st.session_state.chat_history)

        # 3. Append Gemini's response to history
        st.session_state.chat_history.append(
            {"role": "model", "parts": [{"text": ai_response}]}
        )

        # 4. Re-run to refresh the chat display with the new messages
        st.rerun()
