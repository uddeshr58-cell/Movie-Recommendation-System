
import streamlit as st
import pandas as pd

st.set_page_config(page_title="Movie Recommendation System")

st.title("🎬 Movie Recommendation System")
st.write("Find movies you may enjoy!")

@st.cache_data
def load_data():
    return pd.read_csv("movies[1].csv")

try:
    movies = load_data()
    st.success("Movie dataset loaded successfully!")

    movie_column = "title" if "title" in movies.columns else movies.columns[0]

    selected_movie = st.selectbox(
        "Select a movie",
        movies[movie_column].dropna().unique()
    )

    if st.button("Recommend Movies"):
        st.subheader("Recommended Movies")
        st.write("Movies similar to:", selected_movie)
        st.dataframe(
            movies[movies[movie_column] != selected_movie].head(5)
        )

except Exception as e:
    st.error(f"Unable to load dataset: {e}")

