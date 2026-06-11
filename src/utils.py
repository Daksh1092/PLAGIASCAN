def generate_report(results):

    sorted_results = sorted(
        results,
        key=lambda x: x[1],
        reverse=True
    )

    return sorted_results