import streamlit as st
import pandas as pd
import plotly.express as px

from recommender import recommend, get_movie_list


st.title("🎬 Content Based Movie Recommendation Engine")


movie_list = get_movie_list()


selected_movie = st.selectbox(
    "Search Movie",
    movie_list
)


if st.button("Recommend"):

    recommendations = recommend(selected_movie)


    st.subheader("Top 5 Similar Movies")


    movies = []
    scores = []


    for movie, score in recommendations:

        st.write(
            f"🎬 {movie} - {score}%"
        )

        movies.append(movie)
        scores.append(score)



    chart = pd.DataFrame(
        {
            "Movie": movies,
            "Similarity": scores
        }
    )


    fig = px.bar(
        chart,
        x="Similarity",
        y="Movie",
        orientation="h",
        title="Movie Similarity Percentage"
    )


    st.plotly_chart(fig)