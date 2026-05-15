
import streamlit as st
import joblib
from pathlib import Path

MODEL_PATH = Path(__file__).resolve().parent / 'model.pkl'


@st.cache_resource
def load_model(path: Path):
    return joblib.load(path)


model = load_model(MODEL_PATH)


st.title('IMDB Sentiment Analysis App')


review = st.text_area('Enter Movie Review')


if st.button('Predict'):
    if not review or not review.strip():
        st.warning('Please enter a movie review before predicting.')
    else:
        prediction = model.predict([review])[0]

        if prediction == 1:
            st.success('Positive Review')
        else:
            st.error('Negative Review')