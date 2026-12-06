<div align="center">

## 🎬 CineMatch
### 🍿 Content-Based Movie Recommendation System

Discover movies you'll love. Search for a title you enjoy and get five similar recommendations, complete with posters, genres, release years, and overviews.

<br>

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-000000?style=for-the-badge&logo=flask&logoColor=white)
![Scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white)
![TMDB](https://img.shields.io/badge/TMDB_API-01B4E4?style=for-the-badge&logo=themoviedatabase&logoColor=white)

<br>

[**View Live Demo**](https://cinematch-movie-recommendation-system-3x0g.onrender.com/)

</div>

---

## Table of Contents

- [Overview](#overview)
- [Live Demo](#live-demo)
- [Features](#features)
- [Tech Stack](#tech-stack)
- [Dataset and Movie Availability](#dataset-and-movie-availability)
- [Model Training and Recommendation Process](#model-training-and-recommendation-process)
- [Project Structure](#project-structure)
- [Installation and Setup](#installation-and-setup)
- [Future Improvements](#future-improvements)
- [Support the Project](#support-the-project)

---

## Overview

**CineMatch** is a content-based movie recommendation web application built with Python, Flask, and machine learning. It analyzes movie metadata such as genres, keywords, cast, crew, and plot overviews to find films that are similar to the one you select.

Recommendations are precomputed and stored as model files, so results load instantly without retraining the model on every request.

## 🌐 Live Demo

Try the deployed application here:

**[https://cinematch-movie-recommendation-system-3x0g.onrender.com](https://cinematch-movie-recommendation-system-3x0g.onrender.com/)**

> The app is hosted on Render's free tier, so the first load may take a few seconds while the server wakes up.

<div align="center">
  <table>
    <tr>
      <th>Home Page</th>
      <th>Example Search</th>
    </tr>
    <tr>
      <td>
        <img src="https://github.com/user-attachments/assets/4b323d2f-1524-45d3-8fb9-63854ad4f7ce" width="400" alt="CineMatch Home Page">
      </td>
      <td>
        <img src="https://github.com/user-attachments/assets/3fd44e1f-bcb3-4847-b5bd-30272a2bfbaf" width="400" alt="CineMatch Example Search">
      </td>
    </tr>
  </table>
</div>
---

## Features

| Feature | Description |
|---|---|
| **Movie Search** | Search for movies by title, with fuzzy matching for typos and partial names. |
| **Smart Recommendations** | Get five similar movies based on the selected title. |
| **Movie Details** | View posters, genres, release years, and descriptions. |
| **Movie Overviews** | Read a short synopsis of every recommended movie. |
| **TMDB Posters** | Posters are fetched in real time from The Movie Database (TMDB) API. |
| **Fast Results** | Precomputed recommendations load instantly with no retraining. |
| **Responsive Interface** | Clean layout that works across desktop and mobile screens. |

---

## 🛠️ Tech Stack

<br>

| Technology | Purpose |
|---|---|
| ![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white) | Main programming language |
| ![Flask](https://img.shields.io/badge/Flask-000000?style=flat-square&logo=flask&logoColor=white) | Web application framework |
| ![Pandas](https://img.shields.io/badge/Pandas-150458?style=flat-square&logo=pandas&logoColor=white) | Dataset processing |
| ![NumPy](https://img.shields.io/badge/NumPy-013243?style=flat-square&logo=numpy&logoColor=white) | Numerical operations |
| ![Scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?style=flat-square&logo=scikitlearn&logoColor=white) | CountVectorizer and cosine similarity |
| ![NLTK](https://img.shields.io/badge/NLTK-154F5B?style=flat-square&logoColor=white) | Text preprocessing and stemming |
| ![Joblib](https://img.shields.io/badge/Joblib-4B8BBE?style=flat-square&logoColor=white) | Saving and loading model files |
| ![RapidFuzz](https://img.shields.io/badge/RapidFuzz-2E7D32?style=flat-square&logoColor=white) | Fuzzy movie-title matching |
| ![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=flat-square&logo=html5&logoColor=white) | Frontend structure |
| ![CSS3](https://img.shields.io/badge/CSS3-1572B6?style=flat-square&logo=css3&logoColor=white) | Styling and responsive design |
| ![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=flat-square&logo=javascript&logoColor=black) | Frontend interactions |
| ![TMDB](https://img.shields.io/badge/TMDB_API-01B4E4?style=flat-square&logo=themoviedatabase&logoColor=white) | Fetching movie posters |
| ![Render](https://img.shields.io/badge/Render-46E3B7?style=flat-square&logo=render&logoColor=black) | Cloud deployment |

---

## Dataset and Movie Availability

CineMatch is trained on the **[TMDB 5000 Movie Dataset](https://www.kaggle.com/datasets/tmdb/tmdb-movie-metadata)**, which contains roughly 4,800 movies.

| Details | Information |
|---|---|
| Earliest movie release | 1916 |
| Latest movie release | 2017 |
| Total movies | Approximately 4,800 |
| Dataset source | The Movie Database (TMDB) |

### ⚠️ Search Limitations

- You can search for movies released between **1916 and 2017**, provided they exist in the dataset.
- Movies released after 2017 (2018 to 2026) are **not included**, because the model has not been trained on them.
- Search is **title-based**. Release years are shown as movie information and are not a search filter.
- Availability depends on whether the movie title exists in the dataset.

### Dataset Files

| File | Contents |
|---|---|
| `tmdb_5000_movies.csv` | Movie details and metadata |
| `tmdb_5000_credits.csv` | Cast and crew information |

### Features Used for Recommendations

| Feature | Description |
|---|---|
| Title | Movie name |
| Genres | Categories such as Action, Comedy, and Drama |
| Overview | Short description of the movie |
| Keywords | Important terms related to the movie |
| Cast | Actors and actresses |
| Crew | Directors and other production members |

---

## Model Training and Recommendation Process

CineMatch uses **content-based filtering** to recommend movies based on their features and similarities.

### 1. Data Preprocessing

- Load and merge the movies and credits datasets.
- Extract genres, keywords, cast, and director information.
- Clean text data and handle missing values.
- Combine relevant movie features into a single text field called `tags`.
- Apply stemming to normalize similar words.

### 2. Text Vectorization

The model uses **CountVectorizer (Bag of Words)** from Scikit-learn to convert movie tags into numerical vectors.

### 3. Similarity Calculation

**Cosine similarity** measures how close two movie vectors are. Movies with higher similarity scores are considered more relevant to the selected movie.

### 4. Saving the Trained Model

The processed movie data and recommendation results are saved with Joblib as `.pkl` files:

- `movies.pkl`
- `recommendations.pkl`

The Flask application loads these files to generate recommendations without retraining the model.

### 🔄 Recommendation Workflow

```text
        Movie Dataset
              |
              v
      Data Preprocessing
              |
              v
       Feature Extraction
              |
              v
       Text Vectorization
        (CountVectorizer)
              |
              v
       Cosine Similarity
              |
              v
      Save Model using Joblib
              |
              v
       Flask Web Application
              |
              v
        Search Movie Title
              |
              v
     Display Similar Movies
```

---

## 📂 Project Structure

```text
CineMatch/
│
├── app.py
├── requirements.txt
├── .env
├── .gitignore
│
├── model/
│   ├── movies.pkl
│   └── recommendations.pkl
│
├── templates/
│   └── index.html
│
└── static/
    ├── css/
    │   └── style.css
    └── js/
        └── script.js
```

> The original dataset files are not included in this repository. Download them from [Kaggle](https://www.kaggle.com/datasets/tmdb/tmdb-movie-metadata) if you want to retrain the model.

---

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd CineMatch
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it:

```bash
# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the TMDB API

Create a `.env` file in the project root and add your [TMDB API key](https://www.themoviedb.org/settings/api):

```env
TMDB_API_KEY=your_tmdb_api_key
```

### 5. Run the Application

```bash
python app.py
```

Then open your browser and visit:

```text
http://127.0.0.1:5000/
```

---

## 🚀 Future Improvements

- [ ] Genre-based movie filtering
- [ ] Year-based search and filtering
- [ ] Expanded movie database with newer releases
- [ ] Improved recommendation accuracy
- [ ] User accounts and personalized watchlists
- [ ] Movie ratings and reviews

---

<div align="center">
  
⭐ Support the Project

If you like it, don't forget to star the repository! ⭐ on GitHub!. Your support motivates me.

</div>
