import streamlit as st
import pytesseract
import joblib
from PIL import Image
import re

# Cache model
@st.cache_resource
def load_model():
    model = joblib.load("model/model.pkl")
    vectorizer = joblib.load("model/vectorizer.pkl")
    return model, vectorizer

def show_detector():

    st.title(" Fraudulent Job Detection")

    # Load model safely
    try:
        model, vectorizer = load_model()
    except Exception as e:
        st.error(f"Model Load Error: {e}")
        return

    option = st.radio("Select Input Type", ["Job Description", "Job Image"])

    def clean_text(text):
        text = text.lower()
        text = re.sub(r'[^a-zA-Z ]',' ', text)
        return text

    def is_job_related(text):
        keywords = ["job","hiring","salary","experience","qualification",
        "apply","position","company","role","vacancy","skills",
        "responsibilities","requirements","benefits"]
        return any(word in text for word in keywords)

    # TEXT INPUT
    if option == "Job Description":

        job_text = st.text_area("Paste Job Description")

        if st.button("Analyze"):

            clean = clean_text(job_text)

            if not is_job_related(clean):
                st.warning(" Not a job post")
                return

            vector = vectorizer.transform([clean])

            prediction = model.predict(vector)[0]
            prob = model.predict_proba(vector)[0]

            if prediction == 1:
                st.error(" Fake Job")
            else:
                st.success(" Real Job")

            st.write("Confidence:")
            st.write("Real:", round(prob[0]*100,2), "%")
            st.write("Fake:", round(prob[1]*100,2), "%")

    # IMAGE INPUT
    else:

        uploaded_image = st.file_uploader("Upload Image", type=["png","jpg","jpeg","webp"])

        if uploaded_image:

            image = Image.open(uploaded_image)
            st.image(image)

            text = pytesseract.image_to_string(image)

            st.subheader("Extracted Text")
            st.write(text)

            clean = clean_text(text)

            if not is_job_related(clean):
                st.warning(" Not a job post")
                return

            vector = vectorizer.transform([clean])

            prediction = model.predict(vector)[0]
            prob = model.predict_proba(vector)[0]

            if prediction == 1:
                st.error(" Fake Job")
            else:
                st.success(" Real Job")

            st.write("Confidence:")
            st.write("Real:", round(prob[0]*100,2), "%")
            st.write("Fake:", round(prob[1]*100,2), "%")