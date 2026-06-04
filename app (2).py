import streamlit as st
import PyPDF2
from groq import Groq
import os
from groq import Groq

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

st.title("AI Resume Analyzer")
st.write("Upload your resume and get career recommendations!")


def extract_text_from_pdf(pdf_file):
    text = ""
    pdf_reader = PyPDF2.PdfReader(pdf_file)

    for page in pdf_reader.pages:
        extracted = page.extract_text()
        if extracted:
            text += extracted

    return text


def analyze_resume(text):
    prompt = f"""
    Analyze this resume and provide:

    1. Resume Summary
    2. Skills
    3. Strengths
    4. Weaknesses
    5. Suitable Job Roles
    6. Career Recommendations
    7. ATS Score out of 100

    Resume:
    {text}
    """

    chat_completion = client.chat.completions.create(
        messages=[
            {"role": "user", "content": prompt}
        ],
        model="llama-3.3-70b-versatile"
    )

    return chat_completion.choices[0].message.content


uploaded_file = st.file_uploader("Choose a Resume PDF", type=["pdf"])

if uploaded_file is not None:
    st.success("Resume uploaded successfully!")

    text = extract_text_from_pdf(uploaded_file)

    with st.spinner("Analyzing Resume..."):
        result = analyze_resume(text)

    st.subheader("Analysis Result")
    st.write(result)