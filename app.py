
import streamlit as st
import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

st.title("🎬 Movie Recommendation System")

# Load dataset
movies = pd.read_csv("movies[1].csv")

# Select columns
st.write("Dataset Preview")
st.dataframe(movies.head())

# Select movie
movie = st.selectbox("Choose a Movie", movies["title"])

# Recommendation
if st.button("Recommend"):
    cv = CountVectorizer(stop_words="english")
    vectors = cv.fit_transform(movies["genres"].fillna(""))

    similarity = cosine_similarity(vectors)

    index = movies[movies["title"] == movie].index[0]

    scores = list(enumerate(similarity[index]))
    scores = sorted(scores, key=lambda x: x[1], reverse=True)

    st.subheader("Recommended Movies")

    for i, score in scores[1:6]:
        st.write(movies.iloc[i]["title"])

