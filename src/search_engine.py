from googleapiclient.discovery import build

API_KEY = "YOUR_API_KEY"

SEARCH_ENGINE_ID = "YOUR_SEARCH_ENGINE_ID"


def google_search(query, num_results=5):

    service = build(
        "customsearch",
        "v1",
        developerKey=API_KEY
    )

    result = service.cse().list(
        q=query,
        cx=SEARCH_ENGINE_ID,
        num=num_results
    ).execute()

    links = []

    if "items" in result:

        for item in result["items"]:

            links.append(item["link"])

    return links