import streamlit as st
import pickle
import pandas as pd
import requests


#  Function to fetch movie poster

def fetch_poster(movie_id):
    api_key = "6b49a0f7f9b6d27a90d6012c076773aa"
    url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key={api_key}&language=en-US"

    try:
        response = requests.get(url)
        data = response.json()
        print("API Response:", data)
    except Exception as e:
        print("Error:", e)
        return "https://via.placeholder.com/500x750?text=No+Image"

    # check if poster_path exists
    if "poster_path" in data and data["poster_path"]:
        return "https://image.tmdb.org/t/p/w500" + data["poster_path"]
    else:
        # fallback image
        return "https://via.placeholder.com/500x750?text=No+Poster+Found"

# -----------------------------
#  Function to recommend movies
# -----------------------------
def recommend(movie):
    movie_index = movies[movies['title'] == movie].index[0]
    distances = similarity[movie_index]
    movies_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]

    recommended_movie_names = []
    recommended_movie_posters = []
    for i in movies_list:
        movie_id = movies.iloc[i[0]].movie_id
        recommended_movie_names.append(movies.iloc[i[0]].title)
        recommended_movie_posters.append(fetch_poster(movie_id))

    return recommended_movie_names, recommended_movie_posters

# Load data

movies_dict = pickle.load(open('movies_dict.pkl', 'rb'))
movies = pd.DataFrame(movies_dict)

similarity = pickle.load(open('similarity.pkl', 'rb'))


# Streamlit UI

st.title("🎬 Movie Recommender System")

selected_movie_name = st.selectbox(
    'Select a movie you like 👇',
    movies['title'].values
)

if st.button('Recommend'):
    names, posters = recommend(selected_movie_name)

    # Display recommendations in columns
    cols = st.columns(5)
    for i in range(5):
        with cols[i]:
            st.text(names[i])
            st.image(posters[i])
