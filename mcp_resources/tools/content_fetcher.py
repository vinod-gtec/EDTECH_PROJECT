import requests

def fetch_wikipedia_summary(topic):
    """
    Fetches a summary from Wikipedia for the given topic.
    This simulates an MCP tool that provides external context.
    """
    url = f"https://en.wikipedia.org/api/rest_v1/page/summary/{topic.replace(' ', '_')}"
    try:
        resp = requests.get(url, timeout=5)
        resp.raise_for_status()
        data = resp.json()
        return data.get("extract", "No summary found for this topic.")
    except Exception as e:
        return f"Could not fetch Wikipedia information for this topic. Error: {str(e)}"
