import streamlit as st
from pypdf import PdfReader
import pyttsx3

# Page Configuration
st.set_page_config(page_title="PDF Audio Tool", page_icon="🎙️")

# Professional Styling
st.markdown("""
    <style>
    .main { background-color: #f0f2f6; }
    .stButton>button {
        width: 100%;
        border-radius: 5px;
        height: 3em;
        background-color: #007bff;
        color: white;
        font-weight: bold;
    }
    </style>
    """, unsafe_allow_html=True)

# Sidebar - Neutral and Professional
st.sidebar.title("Audio Settings")
st.sidebar.info("Upload your PDF files to start the audio conversion.")

# Main Interface
st.title("🎙️ Your PDF Audio Tool")
st.write("Convert your documents into speech instantly.")

uploaded_file = st.file_uploader("Drag and drop your PDF file here", type="pdf")

if uploaded_file:
    # Display the user's filename dynamically
    st.sidebar.success(f"Selected: {uploaded_file.name}")
    
    # Extracting text from PDF
    reader = PdfReader(uploaded_file)
    text = ""
    for page in reader.pages:
        content = page.extract_text()
        if content:
            text += content
    
    if text:
        st.success("File loaded successfully!")
        
        # Speed Control
        vitesse = st.slider("Reading Speed", 100, 250, 160)
        
        # Final Execution Logic
        if st.button("▶️ Start Reading"):
            engine = pyttsx3.init()
            
            # Voice Detection (Ensuring it picks an English voice if available)
            voices = engine.getProperty('voices')
            for v in voices:
                if "EN" in v.id.upper():
                    engine.setProperty('voice', v.id)
                    break
            
            engine.setProperty('rate', vitesse)
            
            # Direct text-to-speech (No heavy MP3 files created)
            engine.say(text)
            engine.runAndWait()
    else:
        st.error("No text could be extracted from this PDF.")