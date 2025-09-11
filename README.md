# 🎬 Movie Recommendation System

This project is a **content-based movie recommender system** built using the **TMDB dataset**. It analyzes metadata such as movie titles, genres, keywords, cast, and crew to recommend similar movies.
A simple **Flask web application** is provided that allows users to select a movie and get the **top 5 recommended movies**.

---

## 📖 Project Overview

1. **Dataset**

   - The dataset was sourced from **TMDB (The Movie Database)**.
   - It includes information about:
     - Movie titles
     - Overview (description)
     - Genres
     - Keywords
     - Cast and crew

2. **Notebook (`movie-recommender-system.ipynb`)** Inside the Jupyter Notebook, the following steps were carried out:

   - Data cleaning and preprocessing
   - Feature extraction from `overview`, `genres`, `keywords`, `cast`, and `crew`
   - Text processing using **NLTK**:
     - Tokenization
     - Stemming
     - Stopword removal
   - Creating a combined `tags` column to represent each movie’s metadata
   - Vectorization using **CountVectorizer**
   - Calculating similarity between movies using **Cosine Similarity**
   - Exporting the processed data (`movies.pkl`) and similarity matrix (`similarity.pkl`)

   These pickle files are later consumed by the Flask app.

3. **Flask Application**

   - The web app loads the preprocessed movie data and similarity matrix.
   - Users can **search or select a movie** from a dropdown list.
   - On clicking **Recommend**, the app shows the **top 5 most similar movies**.
   - The UI is built using **Tailwind CSS** for a clean and modern look.

---

## ⚠️ Note on Model Files

- The files `movies.pkl` and `similarity.pkl` are **not included** in this repository due to GitHub’s file size limits.
- To generate them, you must run the notebook:

  ```bash
  jupyter notebook movie-recommender-system.ipynb
  ```

  This will create the required model files locally inside the project.

---

## 🛠️ Tech Stack

- **Python** (pandas, numpy, scikit-learn, nltk)
- **Flask** for web framework
- **Tailwind CSS** for frontend UI
- **Jupyter Notebook** for data preprocessing & model building

---

## 📦 Installation & Setup

1. **Clone this repository**

   ```bash
   git clone https://github.com/nishant-nez/Movie-Recommender.git
   cd Movie-Recommender
   ```

2. **Create and activate a virtual environment**

   - Windows:
     ```powershell
     python -m venv venv
     .\venv\Scripts\activate
     ```
   - macOS/Linux:
     ```bash
     python3 -m venv venv
     source venv/bin/activate
     ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

4. **Generate model files (if not already present)**
   Run the Jupyter notebook to create `movies.pkl` and `similarity.pkl`:

   ```bash
   jupyter notebook movie-recommender-system.ipynb
   ```

5. **Run the Flask app**

   ```bash
   python app.py
   ```

   Visit: [http://127.0.0.1:5000](http://127.0.0.1:5000)

---

## 🎨 Features of the Web App

- 🔍 **Searchable movie dropdown**
- ⚡ **Top 5 recommendations** based on cosine similarity
- 🖼️ **Modern UI** with cards

---

## 📸 Screenshots

![Home Page](images/home-page.png)
