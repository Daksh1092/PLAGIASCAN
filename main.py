from src.preprocessing import preprocess

from src.search_engine import google_search

from src.web_scraper import extract_text

from src.similarity import compute_similarity

from src.visualization import plot_scores


def main():

    text = input(
        "Enter text to check plagiarism:\n"
    )

    processed_text = preprocess(text)

    links = google_search(
        text[:100]
    )

    scores = []

    for link in links:

        page_text = extract_text(link)

        page_text = preprocess(page_text)

        similarity = compute_similarity(
            processed_text,
            page_text
        )

        scores.append(similarity)

        print(
            f"{link} : {similarity:.2f}"
        )

    plot_scores(scores)


if __name__ == "__main__":
    main()