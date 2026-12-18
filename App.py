import streamlit as st
from google import genai
from PIL import Image

st.title("Market Analysis Bot")

# API key setup
api_key = st.secrets["GEMINI_API_KEY"]
client = genai.Client(api_key=api_key)

uploaded_file = st.file_uploader("একটি ছবি আপলোড করুন", type=["jpg", "png", "jpeg"])
prompt = st.text_input("ছবিটি সম্পর্কে কোনো প্রশ্ন লিখুন:")

if uploaded_file and prompt:
    if st.button("বিশ্লেষণ শুরু করুন"):
        image = Image.open(uploaded_file)
        st.image(image, caption="আপলোড করা ছবি", use_container_width=True)

        with st.spinner("AI বিশ্লেষণ করছে..."):
            try:
                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=[image, prompt]
                )
                st.subheader("বিশ্লেষণ ফলাফল:")
                st.write(response.text)
            except Exception as e:
                st.error(f"সমস্যা হয়েছে: {e}")
                
