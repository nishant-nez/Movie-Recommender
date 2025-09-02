from flask import Flask, render_template, request
import pickle
import pandas as pd
import numpy as np

app = Flask(__name__)

# Load model files
movies = pickle.load(open("./models/movie_list.pkl", "rb"))
similarity = pickle.load(open("./models/similarity.pkl", "rb"))


def recommend(movie):
    if movie not in movies['title'].values:
        return []

    movie_index = movies[movies['title'] == movie].index[0]
    distances = similarity[movie_index]
    movie_list = sorted(
        list(enumerate(distances)), reverse=True, key=lambda x: x[1]
    )[1:6]  # Top 5 recommendations

    recommendations = []
    for i in movie_list:
        recommendations.append(movies.iloc[i[0]].title)
    return recommendations

@app.route("/", methods=["GET", "POST"])
def index():
    recs = []
    if request.method == "POST":
        movie_name = request.form.get("movie")
        recs = recommend(movie_name)
    return render_template("index.html", movies=movies['title'].values, recs=recs)

if __name__ == "__main__":
    app.run(debug=True)
