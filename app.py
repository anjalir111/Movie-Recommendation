import streamlit as st
import pickle
import pandas as pd

def recommend(movie):
    movie_index = movies[movies['title'] == movie].index[0]
    distances = similarity[movie_index]

    movies_list = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x: x[1]
    )[1:6]

    recommended_movies = []
    for i in movies_list:
        recommended_movies.append(movies.iloc[i[0]].title)

    return recommended_movies

movies_dict = pickle.load(open('movie_dict.pkl', 'rb'))
movies = pd.DataFrame(movies_dict)

similarity = pickle.load(open('similarity.pkl', 'rb'))

st.title('🎬 Movie Match')

selected_movie_name = st.selectbox(
    'Find movies similar to the one you love',
    movies['title'].values
)

if st.button("Recommend Movies"):
    recommended_movie_names = recommend(selected_movie_name)

    st.markdown("### 🍿 Recommended Movies For You")

    for idx, movie in enumerate(recommended_movie_names, start=1):
        st.markdown(
            f"""
            <div style="
                background-color:#1f2937;
                padding:16px;
                border-radius:12px;
                margin-bottom:12px;
                font-size:18px;
                color:#f9fafb;
                box-shadow:0 4px 10px rgba(0,0,0,0.25);
            ">
                🎬 <b>{idx}. {movie}</b>
            </div>
            """,
            unsafe_allow_html=True
        )