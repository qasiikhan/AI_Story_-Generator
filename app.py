import streamlit as st
from google import genai
import time

# Page configuration
st.set_page_config(page_title="AI Story Generator", page_icon="📝", layout="centered")

# Developer Sidebar Profile
st.sidebar.markdown("### 👨‍💻 Developer Profile")
st.sidebar.markdown("**Name:** Qasim Iqbal")
st.sidebar.markdown("**Profession:** Software Engineering Student")
st.sidebar.markdown("---")
st.sidebar.write("Project powered by **DiziVerse TR**")

# Main Application Title
st.title("📝 DiziVerse TR - AI Story Generator")

# User Inputs
genre = st.selectbox("Story ka Genre select karein:", ["Drama", "Action", "Suspense/Thriller", "Romance", "Horror"])
character = st.text_input("Main Character ka naam:")
plot_twist = st.text_area("Kahani mein kya Twist hona chahiye?")
word_limit = st.slider("Words Limit", min_value=100, max_value=1000, value=300, step=50)
api_key = st.text_input("Apni Google Gemini API Key yahan paste karein:", type="password")

# Logic Implementation
if st.button("✨ Generate Story"):
    if not api_key:
        st.error("❌ Please API Key darj karein!")
    elif not character or not plot_twist:
        st.warning("⚠️ Please saari fields bharein.")
    else:
        with st.spinner("🤖 AI kahani likh raha hai..."):
            try:
                start_time = time.time()
                client = genai.Client(api_key=api_key)
                
                # Sahi Prompt Engineering String (Quotes Fixed)
                prompt = f"Write a creative {genre} story in Roman Urdu/Hindi. Main character: {character}. Plot twist: {plot_twist}. Word limit: {word_limit} words."
                
                response = client.models.generate_content(model='gemini-2.5-flash', contents=prompt)
                latency = round(time.time() - start_time, 2)
                
                st.success(f"✅ Taiyar Hai! (Took {latency}s)")
                st.write(response.text)
            except Exception as e:
                st.error(f"❌ Error: {e}")