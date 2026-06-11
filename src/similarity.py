from sklearn.feature_extraction.text import TfidfVectorizer

from sklearn.metrics.pairwise import cosine_similarity


def compute_similarity(
        user_text,
        web_text
):

    tfidf = TfidfVectorizer()

    vectors = tfidf.fit_transform(
        [user_text, web_text]
    )

    similarity = cosine_similarity(
        vectors[0],
        vectors[1]
    )

    return similarity[0][0]