from fastapi import FastAPI, HTTPException
import pickle
import pandas as pd

app = FastAPI()

print("Sedang meload model.....Tunggu sebentar")
movies = pickle.load(open('movies.pkl', 'rb'))
similarity = pickle.load(open('similarity.pkl', 'rb'))
print('Model siap digunakan')

@app.get("/")
def read_root():
    return {"message": "Hello! Ini adalah API Rekomendasi Film Netflix"}

@app.get("/recommend/{judul_film}")
def get_recommendation(judul_film: str):
    if judul_film not in movies['title'].values:
        raise HTTPException(status_code=404, detail="Maaf, film tidak ditemukan")
    
    movie_index = movies[movies['title'] == judul_film].index[0]
    distances = similarity[movie_index]
    movies_list = sorted(list(enumerate(distances)), key=lambda x: x[1], reverse=True)[1:6]
    
    hasil_rekomendasi = []
    for i in movies_list:
        hasil_rekomendasi.append(movies.iloc[i[0]].title)
        
    return {
        "film_pilihan _kamu": judul_film,
        "rekomendasi": hasil_rekomendasi
    }