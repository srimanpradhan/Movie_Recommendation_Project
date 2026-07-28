import ast
import pandas as pd

from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# Load Dataset

movies = pd.read_csv("dataset/tmdb_5000_movies.csv")
credits = pd.read_csv("dataset/tmdb_5000_credits.csv")


# Select columns

movies = movies[['id', 'title', 'overview', 'genres', 'keywords']]

credits = credits[['title', 'cast', 'crew']]


# Merge datasets

movies = movies.merge(credits, on="title")


movies = movies[
    ['id','title','overview','genres','keywords','cast','crew']
]


# Remove null values

movies.dropna(inplace=True)



# Convert genres and keywords

def convert(text):
    L = []

    for i in ast.literal_eval(text):
        L.append(i['name'])

    return L


movies['genres'] = movies['genres'].apply(convert)
movies['keywords'] = movies['keywords'].apply(convert)



# Extract top 3 cast members

def convert_cast(text):

    L = []
    counter = 0

    for i in ast.literal_eval(text):

        if counter < 3:
            L.append(i['name'])
            counter += 1

        else:
            break

    return L



movies['cast'] = movies['cast'].apply(convert_cast)



# Extract director

def fetch_director(text):

    L = []

    for i in ast.literal_eval(text):

        if i['job'] == "Director":
            L.append(i['name'])
            break

    return L



movies['crew'] = movies['crew'].apply(fetch_director)



# Cleaning text

movies['overview'] = movies['overview'].apply(lambda x:x.split())


movies['genres'] = movies['genres'].apply(
    lambda x:[i.replace(" ","") for i in x]
)

movies['keywords'] = movies['keywords'].apply(
    lambda x:[i.replace(" ","") for i in x]
)

movies['cast'] = movies['cast'].apply(
    lambda x:[i.replace(" ","") for i in x]
)

movies['crew'] = movies['crew'].apply(
    lambda x:[i.replace(" ","") for i in x]
)



# Create tags

movies['tags'] = (
    movies['overview']
    + movies['genres']
    + movies['keywords']
    + movies['cast']
    + movies['crew']
)



movies['tags'] = movies['tags'].apply(
    lambda x:" ".join(x)
)



new_df = movies[['id','title','tags']]



# Vectorization

cv = CountVectorizer(
    max_features=5000,
    stop_words="english"
)


vectors = cv.fit_transform(
    new_df['tags']
).toarray()



# Similarity Matrix

similarity = cosine_similarity(vectors)



# Recommendation Function

def recommend(movie):

    index = new_df[
        new_df['title'] == movie
    ].index[0]


    distances = similarity[index]


    movie_list = sorted(
        enumerate(distances),
        reverse=True,
        key=lambda x:x[1]
    )


    recommendations = []


    for i in movie_list[1:6]:

        recommendations.append(
            (
                new_df.iloc[i[0]].title,
                round(i[1]*100,2)
            )
        )


    return recommendations



# Movie names for Streamlit dropdown

def get_movie_list():

    return new_df['title'].values