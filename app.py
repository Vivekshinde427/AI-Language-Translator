import streamlit as st
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain
import os
from constants import ai_api_key

api_key = ai_api_key

# Initialize LLM
llm = ChatGoogleGenerativeAI(api_key=api_key, model="gemini-2.5-flash")
prompt = PromptTemplate(
    input_variables=["text", "language"],
    template="Translate the following sentence '{text}' into {language} do not need explaination just the given translated language:"
)
chain = LLMChain(llm=llm, prompt=prompt)

# Page configuration
st.set_page_config(
    page_title="🌐 AI Language Translator",
    page_icon="🌍",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Sidebar
st.sidebar.title("Translator Settings")
language_list = [
    "Spanish", "French", "German", "Chinese", "Japanese",
    "Korean", "Hindi", "Arabic", "Russian", "Portuguese",
    "Italian", "Dutch", "Turkish", "Swedish", "Greek","English","Marathi"
]
target_language = st.sidebar.selectbox("Select Target Language", language_list)

st.title("🌐 AI Language Translator")
st.subheader("🌍 AI-Powered Translation using Generative AI, Large Language Models & LangChain")

# Input
text = st.text_area("Enter text to translate here:", height=150)

# Translate button
if st.button("Translate"):
    if text:
        with st.spinner("Translating..."):
            try:
                translation = chain.run({"text": text, "language": target_language})
                st.success("✅ Translation Complete!")
                st.markdown(f"**Translated Text ({target_language}):**")
                st.info(translation)
            except Exception as e:
                st.error(f"Error: {e}")
    else:
        st.warning("Please enter text to translate!")
