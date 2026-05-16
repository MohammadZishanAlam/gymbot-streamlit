import streamlit as st
import google.generativeai as genai
import os
from dotenv import load_dotenv

# Load local environment variables (if running on your laptop)
load_dotenv()

# Page Setup
st.set_page_config(page_title="Gymbot AI")
st.title("Gymbot: Your Personal Fitness AI")
st.write("Ask me about workout plans, diet tips, or gym schedules!")

# Safely get the API key (Works locally and on Streamlit Cloud)
api_key = os.getenv("GEMINI_API_KEY")
if "GEMINI_API_KEY" in st.secrets:
    api_key = st.secrets["GEMINI_API_KEY"]

if not api_key:
    st.error("Missing Gemini API Key! Please add it to your .env file or Streamlit Secrets.")
    st.stop()

# Configure Gemini
genai.configure(api_key=api_key)

# The "Agentic" Persona
system_instruction = """
You are Gymbot, an expert fitness instructor and gym assistant. 
Provide clear, motivating, and accurate advice on workouts and nutrition. 
If asked about gym hours, state we are open 24/7.
"""

# Initialize the Model
model = genai.GenerativeModel(
    "gemini-1.5-flash",
    system_instruction=system_instruction
)

# Initialize Chat Memory in Streamlit Session State
if "chat_session" not in st.session_state:
    st.session_state.chat_session = model.start_chat(history=[])

# Display previous messages
for message in st.session_state.chat_session.history:
    role = "assistant" if message.role == "model" else "user"
    with st.chat_message(role):
        st.markdown(message.parts[0].text)

# The Chat Input Box
prompt = st.chat_input("Ask me a fitness question...")

if prompt:
    # Show user message
    with st.chat_message("user"):
        st.markdown(prompt)
    
    # Get and show AI response
    with st.chat_message("assistant"):
        response = st.session_state.chat_session.send_message(prompt)
        st.markdown(response.text)