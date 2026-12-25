import streamlit as st
from google import genai

# Page Title
st.title("🤖 My Personal AI Study Assistant")
st.write("Powered by Google Gemini AI & Streamlit!")

# 1. Setup Gemini Client securely using Streamlit Secrets
try:
    API_KEY = st.secrets["GEMINI_API_KEY"]
except Exception:
    API_KEY = ""

# 2. User Input Area
task = st.selectbox(
    "What would you like the AI to do?",
    ["Summarize Notes into Bullet Points", "Explain Topic Simply", "Ask Any Question"]
)

user_text = st.text_area("Paste your text or type your question here:", height=150)

# 3. Generate AI Response
if st.button("✨ Generate Answer"):
    if not API_KEY:
        st.error("API Key not found! Please add GEMINI_API_KEY in Streamlit Secrets.")
    elif not user_text.strip():
        st.warning("Please enter some text or a question first!")
    else:
        with st.spinner("AI is thinking..."):
            try:
                client = genai.Client(api_key=API_KEY)
                prompt = f"Task: {task}\n\nContent: {user_text}"
                
                # তোমার অ্যাকাউন্টে চালু থাকা সেরা মডেলটি অটোমেটিক খুঁজে নেওয়া
                available_models = [
                    m.name for m in client.models.list()
                    if "gemini" in m.name and "flash" in m.name
                ]
                selected_model = available_models[0] if available_models else "gemini-2.0-flash"
                
                response = client.models.generate_content(
                    model=selected_model,
                    contents=prompt
                )
                
                st.subheader("💡 AI Response:")
                st.write(response.text)
            except Exception as e:
                st.error(f"An error occurred: {e}")