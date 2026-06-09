import streamlit as st
import PyPDF2
import io
import os
from openai import OpenAI
from  dotenv import load_dotenv

load_dotenv()

st.set_page_config(page_title="AI Resume Critiquer", page_icon="📄", layout="wide")

st.title("AI Resume Critiquer")
st.markdown("Upload your resume in PDF format, and let our AI provide you with personalized feedback to help you improve it!")

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
uploaded_file=st.file_uploader("Upload your resume (PDF or Txt)", type=["pdf", "txt"])
job_role =st.text_input("Enter the job role you are applying for (optional)")

analyze=st.button("Analyze Resume")
def extract_text_from_pdf(pdf_file):
    pdf_reader=PyPDF2.PdfReader(pdf_file)
    text=""
    for page in pdf_reader.pages:
        text+=page.extract_text() + "\n"
    return text

def extract_text_from_file(uploaded_file):
    if uploaded_file.type=="application/pdf":
        return extract_text_from_pdf(io.BytesIO(uploaded_file.read()))
    return uploaded_file.read().decode("utf-8")
if analyze and uploaded_file is not None:
    try:
        file_content= extract_text_from_file(uploaded_file)
         
        if not file_content.strip():
            st.error("The uploaded file is empty. Please upload a valid resume.")
            st.stop()

        prompt=f"""Please review the following resume content and provide constructive feedback on how to improve it for a {job_role} application.
        Focus on the following aspects:
        1. Content clarity and relevance
        2. Skills presentation
        3. Expereince description
        4. Specific suggestions for {job_role} applications

        Resume Content:
        {file_content}

        please provude specific feedback on how to improve it, focusing on the following aspects"""

        client=OpenAI(api_key=OPENAI_API_KEY)
        response=client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are an expert career coach specializing in resume reviews."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=500,
            temperature=0.7
        )
        st.markdown("### AI Feedback:")
        st.markdown(response.choices[0].message.content)


    except Exception as e:
        st.error(f"An error occurred while processing the resume: {str(e)}")
elif analyze:
    st.error("Please upload a resume file before clicking Analyze.")    