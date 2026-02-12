# 🎬 Netflix Movie Recommendation System

A Content-Based Filtering recommendation system that suggests movies based on plot similarity (synopsis). Built with **Python**, **Streamlit**, and **FastAPI**.

## 🚀 Features
- **Smart Search:** Find movies even with typos (fuzzy matching).
- **Interactive UI:** Clean and simple interface using Streamlit.
- **Dual Mode:** - **Web App:** For direct user interaction.
  - **REST API:** FastAPI endpoint for developer integration.

## 🛠️ Tech Stack
- **Language:** Python 3.9+
- **Machine Learning:** Scikit-Learn (TF-IDF Vectorizer, Cosine Similarity)
- **Web Framework:** Streamlit
- **API Framework:** FastAPI & Uvicorn
- **Data Processing:** Pandas

## 💻 How to Run Locally

### 1. Clone the Repository
```bash
git clone [https://github.com/Adnin03/netflix-recommender.git](https://github.com/Adnin03/netflix-recommender.git)
cd netflix-recommender
```

### 2. Install Dependencies
Supaya tidak error, install dulu semua library yang dibutuhkan:
```bash
pip install -r requirements.txt
```

### 3. Cara Menjalankan Website (Streamlit)
```bash
streamlit run app.py
```

### 4. Cara Menjalankan API (FastAPI)
```bash
uvicorn api:app --reload
```
