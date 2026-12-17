from urllib import request

import streamlit as st
import pickle
import pandas as pd
import numpy as np
import requests

def fetch_poster(movie_id):

    api_key = "f1827c3ced0dd01824b3550ffa67034e"

    url = f"https://api.themoviedb.org/3/movie/{movie_id}"

    response = requests.get(
        url,
        params={
            "api_key": api_key,
            "language": "en-US"
        }
    )

    data = response.json()

    print(data)

    poster_path = data.get('poster_path')

    if poster_path:
        return f"https://image.tmdb.org/t/p/w500/{poster_path}"

    return "https://placehold.co/500x750?text=No+Poster+Available"





def recommend(movie):

    index = movies[movies['title'] == movie].index[0]

    distance = similarity[index]

    movie_list = sorted(
        list(enumerate(distance)),
        reverse=True,
        key=lambda x: x[1]
    )[1:6]

    recommended_movies = []
    recommend_movies_poster = []

    for i in movie_list:

        movie_index = i[0]

        # Get actual TMDB movie ID
        movie_id = movies.iloc[movie_index]['movie_id']

        movie_title = movies.iloc[movie_index]['title']

        recommended_movies.append(movie_title)

        recommend_movies_poster.append(fetch_poster(movie_id))

    return recommended_movies, recommend_movies_poster


similarity = pickle.load(open('similarity.pkl', 'rb'))

movies_dict = pickle.load(open('movies_dict.pkl', 'rb'))
movies= pd.DataFrame(movies_dict)

st.title('Movies Recommendation System')
selected_movies_name= st.selectbox(
    'Choose a movie to recommend',
    movies['title'].values
)


if st.button('Show Recommendation'):

    recommended_movie_names, recommended_movie_posters = recommend(selected_movies_name)

    st.subheader("Recommended Movies")

    col1, col2, col3, col4, col5 = st.columns(5)

    with col1:
        st.text(recommended_movie_names[0])
        st.image(recommended_movie_posters[0])

    with col2:
        st.text(recommended_movie_names[1])
        st.image(recommended_movie_posters[1])

    with col3:
        st.text(recommended_movie_names[2])
        st.image(recommended_movie_posters[2])

    with col4:
        st.text(recommended_movie_names[3])
        st.image(recommended_movie_posters[3])

    with col5:
        st.text(recommended_movie_names[4])
        st.image(recommended_movie_posters[4])