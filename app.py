import streamlit as st
import pickle
import pandas as pd

movies = pickle.load(open('movies.pkl', 'rb'))
similarity = pickle.load(open('similarity.pkl', 'rb'))

movies_list = movies['title'].values

def recommend(movie):
    movie_index = movies[movies['title'] == movie].index[0]
    distances = similarity[movie_index]
    movies_list = sorted(list(enumerate(distances)), key=lambda x: x[1], reverse=True)[1:6]
    
    recommended_movies = []
    
    for i in movies_list:
        recommended_movies.append(movies.iloc[i[0]].title)
        
    return recommended_movies

st.header('🎬 Teman Nonton Netflix')
st.markdown("---") 

st.info("ℹ️ **Info:** Dataset ini berisi film Netflix s.d. tahun 2024. Film terbaru mungkin belum ada.")

st.write("Silakan **ketik judul film** di kotak bawah ini untuk mencari:")

selected_movie = st.selectbox(
    label="Ketik judul film...",
    options=movies_list,
    index=None, 
    placeholder="Cari film... (Contoh: Avengers, Naruto)"
)

# Tombol Cari
if st.button('Rekomendasi Saya!'):
    try:
        recommendations = recommend(selected_movie)
        st.success('Ini dia film yang mungkin kamu suka: ')
        
        for i, movie in enumerate (recommendations, 1):
            st.write(f'{i}. {movie}')
            
    except Exception as e:
        st.error('Waduh, ada kesalahan sistem. Coba pilih judul lain')