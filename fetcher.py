import feedparser
import requests
import urllib.parse

def fetch_papers(query="all", max_results=50):
    # Enforce 2026 date filter
    date_filter = "submittedDate:[202601010000 TO 202612312359]"
    if query == "all":
        full_query = date_filter
    else:
        full_query = f"{query} AND {date_filter}"
        
    encoded_query = urllib.parse.quote(full_query)
    url = f"http://export.arxiv.org/api/query?search_query={encoded_query}&start=0&max_results={max_results}&sortBy=submittedDate&sortOrder=descending"
    
    try:
        # Using requests allows us to easily set timeouts and check for HTTP errors
        response = requests.get(url, timeout=15)
        response.raise_for_status()
        feed = feedparser.parse(response.content)

        papers = []

        for entry in feed.entries:
            # Strict filtering to exclude non-2026 papers
            if 'published' in entry and not entry.published.startswith("2026"):
                continue

            papers.append({
                "title": entry.title,
                "authors": [a.name for a in entry.authors],
                "summary": entry.summary,
                "published": entry.published,
                "link": entry.link
            })

        return papers
    except requests.exceptions.RequestException as e:
        print(f"Error fetching from arXiv API: {e}")
        return []