import matplotlib.pyplot as plt


def plot_scores(scores):

    plt.figure(figsize=(10,5))

    plt.bar(
        range(len(scores)),
        scores
    )

    plt.xlabel("Web Pages")

    plt.ylabel("Similarity")

    plt.title("Plagiarism Similarity Scores")

    plt.savefig(
        "outputs/similarity_plot.png"
    )

    plt.show()