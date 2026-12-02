import streamlit as st
from translate import Translator

st.set_page_config(
    page_title="AI Language Translator",
    page_icon="🌍",
    layout="centered"
)

st.markdown("""
<style>
.stApp {
    background-color: #f3f4ff;
}
.main-title {
    text-align: center;
    color: #4436a8;
    font-size: 36px;
    font-weight: bold;
}
.sub-title {
    text-align: center;
    color: #555577;
    font-size: 17px;
}
.stButton button {
    background-color: #5145cd;
    color: white;
    border-radius: 10px;
    width: 100%;
    height: 45px;
    font-weight: bold;
}
</style>
""", unsafe_allow_html=True)

st.markdown(
    '<p class="main-title">🌍 AI Language Translator</p>',
    unsafe_allow_html=True
)

st.markdown(
    '<p class="sub-title">Break language barriers with easy translation!</p>',
    unsafe_allow_html=True
)

st.divider()

languages = {
    "English": "en",
    "Tamil": "ta",
    "Hindi": "hi",
    "French": "fr",
    "German": "de",
    "Spanish": "es"
}

text = st.text_area(
    "✍️ Enter Your Text",
    placeholder="Type something here...",
    height=150
)

col1, col2 = st.columns(2)

with col1:
    source = st.selectbox(
        "From Language",
        list(languages.keys())
    )

with col2:
    target = st.selectbox(
        "To Language",
        list(languages.keys()),
        index=1
    )

if st.button("🌐 Translate Now"):

    if not text.strip():
        st.warning("Please enter some text.")

    elif len(text) > 500:
        st.warning("Maximum 500 characters allowed.")

    elif source == target:
        st.warning("Please select different languages.")

    else:
        try:
            translator = Translator(
                from_lang=languages[source],
                to_lang=languages[target]
            )

            result = translator.translate(text)

            st.success("Translation Completed Successfully!")

            st.subheader("📝 Translated Text")

            st.text_area(
                "Your Translation",
                value=result,
                height=150
            )

            st.info("Select the translated text and press Ctrl + C to copy.")

        except Exception as e:
            st.error("Translation service is unavailable.")
            st.caption(str(e))

st.divider()

st.markdown(
    "<center>Made with ❤️ | CodeAlpha AI Internship</center>",
    unsafe_allow_html=True
)