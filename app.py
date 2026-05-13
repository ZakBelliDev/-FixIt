
import streamlit as st
import google.generativeai as genai

# Setup
genai.configure(api_key="AIzaSyDGgcy2fpjLhnq9GNBa3gAvu87GtehHJI8")
model = genai.GenerativeModel('gemini-3.1-flash-lite')

# --- UI CONFIGURATION ---
st.set_page_config(page_title="FixIt", page_icon="✨", layout="centered")

# Custom CSS for a cleaner, mobile-first look
# Custom CSS for a cleaner, mobile-first look
st.markdown("""
    <style>
    .main { background-color: #f8f9fa; }
    div.stButton > button:first-child {
        width: 100%;
        border-radius: 10px;
        height: 3em;
        background-color: #007bff;
        color: white;
        border: none;
    }
    .stTextArea textarea {
        border-radius: 15px;
        border: 1px solid #ddd;
    }
    /* Simple mobile padding adjustment */
    @media (max-width: 640px) {
        .block-container { padding: 1rem; }
    }
    </style>
    """, unsafe_allow_html=True)

st.title("✨ FixIt")
st.caption("Perfect grammar, one tap away.")

# --- APP LOGIC ---

# Sidebar for options (works well on both PC and Mobile)
with st.sidebar:
    st.header("Settings")
    tone = st.radio("Choose Tone:", ["Natural", "Formal", "Casual"])
    st.info("The output box has a 'Copy' button in the top right corner.")

# Text Input
user_input = st.text_area("Paste your sentence:", height=150, placeholder="Enter text here...")

col1, col2 = st.columns([4, 1])

with col1:
    submit = st.button("✨ Fix Sentence")
with col2:
    # A quick way to refresh the app and clear input
    clear = st.button("🗑️")

if submit and user_input:
    with st.spinner('Polishing...'):
        prompt = f"Rewrite the following sentence to be grammatically correct and {tone.lower()}. Provide ONLY the result: {user_input}"
        
        try:
            response = model.generate_content(prompt)
            corrected_text = response.text.strip()

            st.markdown("---")
            st.subheader("Result:")
            # 'st.code' is best for "one-tap copy" on mobile
            st.code(corrected_text, language=None)
            
            # Show a small tip for mobile users
            st.toast("Ready to copy!")
            
        except Exception as e:
            st.error(f"Error: {e}")
elif submit and not user_input:
    st.warning("Please enter a sentence first!")

if clear:
    st.rerun()