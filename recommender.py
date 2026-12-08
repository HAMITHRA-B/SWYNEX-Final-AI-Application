
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def recommend_resources(
    query,
    subject=None,
    level=None,
    top_n=5,
    csv_path="study_resources.csv"
):
    """
    Recommend study resources using TF-IDF
    and cosine similarity.
    """

    if not isinstance(query, str) or not query.strip():
        raise ValueError("Please enter a valid search query.")

    if top_n < 1:
        raise ValueError("top_n must be at least 1.")

    # Load the study resources
    try:
        data = pd.read_csv(csv_path)
    except FileNotFoundError:
        raise FileNotFoundError(
            f"Dataset not found: {csv_path}"
        )

    required_columns = [
        "Subject", "Topic", "Level", "Resource title"
    ]

    if not all(col in data.columns for col in required_columns):
        raise ValueError("Dataset columns are missing.")

    if data.empty:
        return pd.DataFrame()

    # Remove incomplete records
    data = data.dropna(subset=required_columns).copy()

    # Filter by subject
    if subject and subject != "All":
        data = data[
            data["Subject"].str.lower() == subject.lower()
        ]

    # Filter by difficulty level
    if level and level != "All":
        data = data[
            data["Level"].str.lower() == level.lower()
        ]

    if data.empty:
        return pd.DataFrame()

    # Combine resource information
    data["combined_text"] = (
        data["Subject"] + " " +
        data["Topic"] + " " +
        data["Level"] + " " +
        data["Resource title"]
    )

    # Convert text into TF-IDF vectors
    vectorizer = TfidfVectorizer(stop_words="english")

    resource_vectors = vectorizer.fit_transform(
        data["combined_text"]
    )

    query_vector = vectorizer.transform([query])

    # Calculate cosine similarity
    similarity_scores = cosine_similarity(
        query_vector,
        resource_vectors
    ).flatten()

    # Store similarity scores
    data["Similarity Score"] = similarity_scores

    # Sort by relevance
    recommendations = data.sort_values(
        by="Similarity Score",
        ascending=False
    ).head(top_n)

    # Return useful columns
    return recommendations[
        [
            "Subject",
            "Topic",
            "Level",
            "Resource title",
            "Similarity Score"
        ]
    ].reset_index(drop=True)
