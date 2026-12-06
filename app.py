
import os
import re
import ast
import joblib
import requests
from flask import Flask, render_template, request, jsonify
from rapidfuzz import process, fuzz

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_DIR = os.path.join(BASE_DIR, "model")

app = Flask(__name__)

def load_pickle(filename, required=True):
    path = os.path.join(MODEL_DIR, filename)
    if not os.path.exists(path):
        if required:
            raise FileNotFoundError(
                f"Missing {path}. Copy your saved model file into the model/ folder."
            )
        return None
    return joblib.load(path)

movies = load_pickle("movies.pkl")
recommendations = load_pickle("recommendations.pkl", required=False)
similarity = None

if recommendations is None:
    similarity = load_pickle("similarity.pkl", required=False)

if recommendations is None and similarity is None:
    raise FileNotFoundError(
        "Add either model/recommendations.pkl or model/similarity.pkl."
    )

# Keep the original DataFrame index aligned with the similarity matrix.
movies = movies.reset_index(drop=True)
titles = movies["title"].fillna("").astype(str).tolist()

def normalize(value):
    return re.sub(r"[^a-z0-9]", "", str(value).lower())

normalized_titles = [normalize(title) for title in titles]

def find_movie(query):
    query_norm = normalize(query)
    if not query_norm:
        return None, 0

    # Exact normalized match first (ignores punctuation, spaces and case).
    for idx, title_norm in enumerate(normalized_titles):
        if title_norm == query_norm:
            return idx, 100

    match = process.extractOne(
        query_norm,
        normalized_titles,
        scorer=fuzz.WRatio
    )
    if not match:
        return None, 0

    matched_norm, score, idx = match
    if score < 65:
        return None, score
    return idx, score

def get_recommendation_indices(index):
    if recommendations is not None:
        # Supports a dictionary {movie_index: [recommended_indices]}.
        if isinstance(recommendations, dict):
            values = recommendations.get(index, recommendations.get(str(index), []))
        else:
            values = recommendations[index]
        return [int(i) for i in list(values)[:5] if int(i) != index]

    row = similarity[index]
    ranked = sorted(enumerate(row), key=lambda item: item[1], reverse=True)
    return [int(i) for i, score in ranked if i != index][:5]

def as_list(value):
    if isinstance(value, list):
        return value
    if value is None:
        return []
    return [str(value)]

def tmdb_poster(movie_id):
    """Poster lookup is optional. Set TMDB_API_KEY in your environment."""
    api_key = os.getenv("TMDB_API_KEY")
    if not api_key or not movie_id:
        return None
    try:
        response = requests.get(
            f"https://api.themoviedb.org/3/movie/{int(movie_id)}",
            params={"api_key": api_key},
            timeout=4
        )
        if response.ok:
            poster_path = response.json().get("poster_path")
            if poster_path:
                return f"https://image.tmdb.org/t/p/w500{poster_path}"
    except (requests.RequestException, ValueError, TypeError):
        pass
    return None

def format_overview(value):
    if value is None:
        return "No description available."

    # Convert string representation of a list into an actual list
    if isinstance(value, str):
        try:
            parsed = ast.literal_eval(value)
            if isinstance(parsed, list):
                value = parsed
        except (ValueError, SyntaxError):
            pass

    if isinstance(value, list):  # Words to paragraph
        text = " ".join(str(word) for word in value)
    else:
        text = str(value)

    text = re.sub(r"\s+([.,!?;:])", r"\1", text)
    text = re.sub(r"\s+", " ", text).strip()
    if text:   # Capitalize
        text = text[0].upper() + text[1:]

    return text

def movie_card(index):
    row = movies.iloc[int(index)]
    movie_id = row.get("movie_id")
    try:
        movie_id = int(movie_id) if movie_id is not None else None
    except (ValueError, TypeError):
        movie_id = None
    return {
        "title": str(row.get("title", "Untitled")),
        "overview": format_overview(row.get("overview")),
        "genres": as_list(row.get("genres")),
        "cast": as_list(row.get("cast")),
        "crew": as_list(row.get("crew")),
        "movie_id": movie_id,
        "poster": tmdb_poster(movie_id),
    }

@app.route("/", methods=["GET"])
def home():
    return render_template("index.html")

@app.route("/api/recommend", methods=["POST"])
def api_recommend():
    data = request.get_json(silent=True) or request.form
    query = str(data.get("movie", "")).strip()
    if not query:
        return jsonify({"error": "Enter a movie title to search."}), 400

    index, score = find_movie(query)
    if index is None:
        suggestions = process.extract(
            normalize(query), normalized_titles, scorer=fuzz.WRatio, limit=5
        )
        return jsonify({
            "error": "No confident match found in this dataset.",
            "suggestions": [
                {"title": titles[item[2]], "score": round(item[1])}
                for item in suggestions if item[1] >= 35
            ]
        }), 404

    result_indices = get_recommendation_indices(index)
    results = [movie_card(i) for i in result_indices if 0 <= i < len(movies)]
    return jsonify({
        "searched": titles[index],
        "match_score": round(score),
        "movie": movie_card(index),
        "recommendations": results
    })

if __name__ == "__main__":
    app.run(debug=True)
