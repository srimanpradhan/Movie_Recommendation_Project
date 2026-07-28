# 🎬 Content-Based Movie Recommendation Engine

A content-based movie recommendation system that recommends similar movies based on movie metadata using **vector mathematics and cosine similarity**.

This project uses **Python, Pandas, NumPy concepts, Scikit-learn, Plotly, and Streamlit** to build an interactive recommendation engine without using complex predictive machine learning models.

---

# 📌 Project Overview

The system allows users to select a movie and recommends the **Top 5 similar movies** based on:

- Movie genres
- Keywords
- Overview
- Cast
- Director

The similarity between movies is calculated using **Cosine Similarity** after converting movie information into numerical vectors.

---

# 🚀 Features

- Load and process TMDB 5000 movie dataset
- Merge movie metadata and credits dataset
- Extract genres, keywords, cast, and director
- Create combined `tags` column
- Convert text data into numerical vectors
- Calculate similarity using cosine similarity
- Recommend Top 5 similar movies
- Display similarity percentage
- Interactive Streamlit web application
- Plot similarity results using Plotly charts

---

# 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming Language |
| Pandas | Data Processing |
| NumPy | Numerical Computation |
| Scikit-learn | Vectorization and Cosine Similarity |
| Plotly | Data Visualization |
| Streamlit | Web Application |

---

# 📂 Project Structure

```
Movie_Recommendation_Project
│
├── app.py
├── recommender.py
├── README.md
├── requirements.txt
│
├── dataset
│   ├── tmdb_5000_movies.csv
│   └── tmdb_5000_credits.csv
│
└── screenshots
    └── app_preview.png
```

---

# 📊 Dataset

## TMDB 5000 Movie Dataset

Dataset contains:

- Movie details
- Genres
- Keywords
- Cast information
- Crew information
- Ratings

---

# ⚙️ How It Works

## 1. Data Collection

The system loads:

```
tmdb_5000_movies.csv
tmdb_5000_credits.csv
```

---

## 2. Data Preprocessing

Movie and credits datasets are merged using movie title.

Extracted features:

```
Title
Overview
Genres
Keywords
Cast
Director
```

---

## 3. Creating Tags

All important movie information is combined into one column called:

```
tags
```

Example:

```
Avatar

action adventure
space future
SamWorthington
JamesCameron
```

This tags column is used for finding similar movies.

---

## 4. Vectorization

Movie tags are converted into numerical vectors using:

```
CountVectorizer
```

Example:

```
Movie A → [1,0,1,1,0]

Movie B → [1,1,0,1,0]
```

---

## 5. Similarity Calculation

Cosine Similarity is used to calculate similarity between movie vectors.

Formula:

```
Similarity = (A · B) / (||A|| ||B||)
```

Higher similarity means movies are more related.

---

## 6. Recommendation System

The system sorts similarity scores and returns the Top 5 similar movies.

Example:

Input:

```
Spider-Man 3
```

Output:

```
Spider-Man 2              48.51%

Spider-Man                44.81%

The Amazing Spider-Man 2  33.00%

The Amazing Spider-Man    28.91%

Arachnophobia             25.05%
```

---

# 📸 Application Preview

Streamlit application provides:

- Movie search dropdown
- Recommendation button
- Top 5 similar movies
- Similarity percentage
- Plotly visualization

(Add application screenshot here)

---

# 🌐 Streamlit Application

Run the application:

```bash
streamlit run app.py
```

Open browser:

```
http://localhost:8501
```

---

# 📦 Installation

Clone repository:

```bash
git clone https://github.com/srimanpradhan/Movie_Recommendation_Project.git
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run application:

```bash
streamlit run app.py
```

---

# 📋 Requirements

```
pandas
numpy
scikit-learn
streamlit
plotly
```

---

# 🎯 Future Improvements

- Add movie posters using TMDB API
- Add user rating system
- Improve recommendation accuracy
- Add more datasets
- Deploy application online

---

# 👨‍💻 Author

**Sriman Pradhan**

B.Tech Computer Science & Engineering Student

---

# ⭐ Project Type

**Content-Based Movie Recommendation System**

Based on:

- Vector Mathematics
- Text Vectorization
- Cosine Similarity
- Streamlit Web Application
