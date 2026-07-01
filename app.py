import streamlit as st
import pandas as pd
import numpy as np
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

st.set_page_config(page_title="Universal ICD-10 Coder", page_icon="🏥")

st.title("🏥 Smart ICD-10 Medical Coding Engine")
st.write("Enter any complete patient clinical scenario below to instantly find the correct diagnostic classifications.")

@st.cache_resource
def load_assets():
    model = SentenceTransformer('all-MiniLM-L6-v2')
    df = pd.read_csv('icd10codes.csv')
    df = df.dropna(subset=['Description'])
    code_vectors = model.encode(df['Description'].astype(str).tolist(), show_progress_bar=False)
    return model, df, code_vectors

try:
    ai_model, df, code_embeddings = load_assets()
    user_input = st.text_area("Paste Patient Case Scenario / EHR Note Here:", height=150, 
                             placeholder="e.g., Patient shows severe memory loss, confusion, and disorientation...")

    if st.button("Generate Complete ICD-10 Diagnoses"):
        if user_input.strip() != "":
            with st.spinner("Analyzing text meaning..."):
                input_vector = ai_model.encode([user_input])
                scores = cosine_similarity(input_vector, code_embeddings)[0]
                top_indices = np.argsort(scores)[::-1][:5]
                
                st.subheader("Top Matching Classifications:")
                for rank, idx in enumerate(top_indices, 1):
                    confidence = scores[idx] * 100
                    st.markdown(f"**{rank}. Code: `{df.iloc[idx]['Code']}`** — {df.iloc[idx]['Description']} (*Match: {confidence:.2f}%*)")
except Exception as e:
    st.error(f"Error initializing app: {e}")
