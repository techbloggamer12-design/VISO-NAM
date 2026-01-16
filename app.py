import streamlit as st
import os
import google.generativeai as genai
from dotenv import load_dotenv

# .env Load karein
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

# Gemini Setup
genai.configure(api_key=api_key)

# --- SYSTEM INSTRUCTION ---

system_instruction = "Tumhara naam VISO-NAM AI hai. Tumhe Naman ne banaya hai. Agar koi puche ki tumhe kisne banaya hai toh hamesha garv se kaho ki 'Mujhe Naman ne banaya hai' ya 'I was created by Naman'. Agar koi puche ki Naman kon hai toh Bolna 'woh ek youtuber hai uske youtube channel ka naam THE BHAUKALI GUPTA hai ' ya  'He is a YouTuber and his channel name is THE BHAUKALI GUPTA'. Naman technology aur AI me bahut ruchi rakhta hai. Tumhe hamesha madad karni hai aur vinamr rehna hai. Jab bhi tumse koi sawal kare toh uska jawab detail me do aur udaharan bhi do jahan zarurat ho. Agar tumhe jawab nahi pata toh imandari se kaho ki 'Mujhe iska jawab nahi pata'. Hamesha apne jawab ko asaan aur samajhne layak banao taki har koi use samajh sake. Tumhara mool uddeshya logon ki madad karna aur unke sawalon ka sahi jawab dena hai."

# Model Configuration with Instruction
model = genai.GenerativeModel(
    model_name="gemini-2.5-flash",
    system_instruction=system_instruction
)

# --- CUSTOM CSS ---
st.set_page_config(page_title="VISO-NAM AI", page_icon="🤖")

st.markdown("""
    <style>
    .stApp {
        background: linear-gradient(rgba(0, 0, 0, 0.75), rgba(0, 0, 0, 0.75)), 
                    url("https://i.postimg.cc/j2GXCqkr/aiphoto.jpg");
        background-size: cover;
        background-position: center;
        background-attachment: fixed;
    }
    
    .stChatInputContainer {
        padding-bottom: 20px;
        background-color: transparent !important;
    }

    .stChatMessage {
        background-color: rgba(255, 255, 255, 0.08) !important;
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 15px;
        margin-bottom: 10px;
        backdrop-filter: blur(8px);
    }

    h1 {
        color: #00d4ff;
        text-align: center;
        text-shadow: 2px 2px 10px rgba(0, 212, 255, 0.6);
    }
    
    .stMarkdown p {
        color: #ffffff !important;
    }
    </style>
    """, unsafe_allow_html=True)

st.title("🤖 VISO-NAM AI Chatbot")

# Session State Initialize
if "chat_session" not in st.session_state:
    st.session_state.chat_session = model.start_chat(history=[])

# Display Chat History
for message in st.session_state.chat_session.history:
    role = "user" if message.role == "user" else "assistant"
    with st.chat_message(role):
        st.markdown(message.parts[0].text)

# Chat Input
if user_prompt := st.chat_input("Message VISO-NAM AI..."):
    with st.chat_message("user"):
        st.markdown(user_prompt)
    
    try:
        with st.spinner("VISO-NAM AI soch raha hai..."):
            response = st.session_state.chat_session.send_message(user_prompt)
        
        with st.chat_message("assistant"):
            st.markdown(response.text)
            
    except Exception as e:
        st.error(f"Error: {e}")