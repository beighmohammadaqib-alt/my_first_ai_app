import os
import streamlit as st
from groq import Groq

# Easy settings to change
APP_TITLE = "Translator AI"
MODEL = "openai/gpt-oss-20b"

st.set_page_config(page_title=APP_TITLE, page_icon="🌍")

st.title("🌍 Translator AI")
st.write("Translate text between multiple languages.")

api_key = os.environ.get("GROQ_API_KEY")

if not api_key:
    st.error("Groq API key is missing. Please add it in Render settings.")
    st.stop()

languages = [
    "English", "Arabic", "Hindi", "Urdu",
    "Indonesian", "French", "Spanish", "German",
    "Chinese", "Japanese", "Korean", "Portuguese",
    "Russian", "Turkish", "Bengali", "Malay",
    "Tamil", "Telugu", "Italian", "Dutch"
]

col1, col2 = st.columns(2)

with col1:
    source_language = st.selectbox(
        "Translate from", languages, index=0
    )

with col2:
    target_language = st.selectbox(
        "Translate into", languages, index=1
    )

user_text = st.text_area(
    "Enter your text",
    placeholder="Type or paste your text here..."
)

if st.button("🌍 Translate", use_container_width=True):

    if not user_text.strip():
        st.warning("Please enter some text.")

    elif source_language == target_language:
        st.warning("Please select two different languages.")

    else:
        try:
            client = Groq(api_key=api_key)

            with st.spinner("Translating..."):

                response = client.chat.completions.create(
                    model=MODEL,
                    messages=[
                        {
                            "role": "system",
                            "content": (
                                f"Translate the user's text from "
                                f"{source_language} to {target_language}. "
                                "Preserve the original meaning and tone. "
                                "Return only the translated text."
                            )
                        },
                        {
                            "role": "user",
                            "content": user_text
                        }
                    ]
                )

            translated_text = response.choices[0].message.content

            st.subheader("Translation")
            st.write(translated_text)

            st.code(translated_text)

        except Exception:
            st.error(
                "Translation failed. Please try again later."
            )
