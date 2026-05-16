import streamlit as st
import google.generativeai as genai
import os
from dotenv import load_dotenv

# Load local environment variables
load_dotenv()

# Page Setup (Wide layout for a modern feel)
st.set_page_config(page_title="Gymbot AI", layout="wide")

# Custom CSS for Dynamic Light and Dark Modes
st.markdown("""
<style>
    /* ------------------------------------------------ */
    /* LIGHT MODE: Clean Silver & Teal                  */
    /* ------------------------------------------------ */
    @media (prefers-color-scheme: light) {
        .stApp {
            background-color: #F8FAFC;
            color: #1E293B;
        }
        .stSidebar {
            background-color: #F1F5F9;
        }
        h1 {
            color: #0F766E;
            font-weight: 800;
            text-transform: uppercase;
            letter-spacing: 1px;
        }
        h2, h3 {
            color: #334155;
        }
        .stChatMessage {
            background-color: #FFFFFF;
            border-radius: 8px;
            padding: 15px;
            border-left: 4px solid #0D9488;
            box-shadow: 0 1px 2px rgba(0,0,0,0.05);
        }
        .stButton>button {
            background-color: #0D9488;
            color: white;
            font-weight: bold;
            border-radius: 6px;
            border: none;
            width: 100%;
        }
        .stButton>button:hover {
            background-color: #0F766E;
            color: white;
        }
    }

    /* ------------------------------------------------ */
    /* DARK MODE: Midnight Slate & Electric Cyan        */
    /* ------------------------------------------------ */
    @media (prefers-color-scheme: dark) {
        .stApp {
            background-color: #0F172A; /* Deep Midnight Blue */
            color: #F8FAFC;
        }
        .stSidebar {
            background-color: #1E293B; /* Slightly lighter slate for sidebar */
        }
        h1 {
            color: #06B6D4; /* Electric Cyan */
            font-weight: 800;
            text-transform: uppercase;
            letter-spacing: 1.5px;
            background: none; /* Removed the clashing gradient */
            -webkit-text-fill-color: #06B6D4;
        }
        h2, h3, p, span, div {
            color: #E2E8F0 !important;
        }
        /* Muting the caption text in the sidebar */
        .stSidebar .css-17lntkn { 
            color: #94A3B8 !important;
        }
        .stChatMessage {
            background-color: #1E293B;
            border-radius: 8px;
            padding: 15px;
            border-left: 4px solid #06B6D4;
        }
        /* Fix the chat input box styling */
        .stChatInputContainer textarea {
            color: #F8FAFC !important;
            background-color: #1E293B !important;
            border: 1px solid #334155 !important;
        }
        .stButton>button {
            background-color: #06B6D4;
            color: #0F172A !important;
            font-weight: bold;
            border-radius: 6px;
            border: none;
            width: 100%;
        }
        .stButton>button:hover {
            background-color: #22D3EE;
            color: #0F172A !important;
        }
    }
</style>
""", unsafe_allow_html=True)

st.title("Gymbot: AI Fitness & Nutrition")
st.write("Your intelligent trainer for workouts and culturally tailored Indian diets.")

# Safely get the API key
api_key = os.getenv("GEMINI_API_KEY")
if "GEMINI_API_KEY" in st.secrets:
    api_key = st.secrets["GEMINI_API_KEY"]

if not api_key:
    st.error("Missing Gemini API Key! Please add it to your .env file or Streamlit Secrets.")
    st.stop()

# Configure Gemini
genai.configure(api_key=api_key)

# The Upgraded "Agentic" Persona with Strict Diet Rules
system_instruction = """
You are Gymbot, an expert fitness instructor and gym assistant. 
Provide clear, motivating, and accurate advice on workouts and nutrition. 
If asked about gym hours, state we are open 24/7.

CRITICAL DIET RULES:
1. NEVER mention beef or pork under any circumstances. If necessary, use the term "red meat" instead.
2. ALWAYS cater to an Indian audience. Suggest culturally appropriate Indian diet plans.
3. Always provide both vegetarian (e.g., paneer, lentils/dal, chickpeas, soya chunks) and non-vegetarian (e.g., chicken, fish, eggs, red meat) options when discussing meals and protein sources.
"""

# Initialize the Model
model = genai.GenerativeModel(
    "gemini-2.5-flash",
    system_instruction=system_instruction
)

# Initialize Chat Memory
if "chat_session" not in st.session_state:
    st.session_state.chat_session = model.start_chat(history=[])

# Sidebar: Interactive History and Controls
with st.sidebar:
    st.header("Training Session")
    
    # Reset button
    if st.button("Clear Conversation"):
        st.session_state.chat_session = model.start_chat(history=[])
        st.rerun()
        
    st.divider()
    st.subheader("Past History")
    
    # Dynamically list all questions the user has asked during this session
    has_history = False
    for msg in st.session_state.chat_session.history:
        if msg.role == "user":
            st.caption(f"> {msg.parts[0].text}")
            has_history = True
            
    if not has_history:
        st.caption("No questions asked yet.")

# Display previous messages in the main layout
for message in st.session_state.chat_session.history:
    role = "assistant" if message.role == "model" else "user"
    with st.chat_message(role):
        st.markdown(message.parts[0].text)

# The Chat Input Box
prompt = st.chat_input("Ask about an Indian diet plan or workout routine...")

if prompt:
    # Show user message
    with st.chat_message("user"):
        st.markdown(prompt)
    
    # Get and show AI response
    with st.chat_message("assistant"):
        response = st.session_state.chat_session.send_message(prompt)
        st.markdown(response.text)
    
    # Refresh the page to update the sidebar history immediately
    st.rerun()