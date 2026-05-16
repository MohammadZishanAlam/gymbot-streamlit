import streamlit as st
import google.generativeai as genai
import os
from dotenv import load_dotenv

# Load local environment variables
load_dotenv()

# Page Setup (Wide layout for a modern feel)
st.set_page_config(page_title="Gymbot AI", layout="wide")

# Custom CSS for a Modern Gym Aesthetic
st.markdown("""
<style>
    /* Dark theme with high contrast */
    .stApp {
        background-color: #121212;
        color: #E0E0E0;
    }
    .stSidebar {
        background-color: #1A1A1A;
    }
    /* Bold, aggressive typography for headers */
    h1 {
        color: #FF4B4B;
        font-weight: 900;
        text-transform: uppercase;
        letter-spacing: 1.5px;
    }
    h2, h3 {
        color: #FFFFFF;
    }
    /* Styling the chat bubbles */
    .stChatMessage {
        background-color: #242424;
        border-radius: 10px;
        padding: 15px;
        border-left: 4px solid #FF4B4B;
    }
    /* Clean button styling */
    .stButton>button {
        width: 100%;
        border-radius: 5px;
        background-color: #FF4B4B;
        color: white;
        font-weight: bold;
    }
    .stButton>button:hover {
        background-color: #D43F3F;
        color: white;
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