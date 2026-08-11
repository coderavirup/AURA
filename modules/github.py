import requests


def github_search(query):

    url = "https://api.github.com/search/repositories"

    params = {
        "q": query,
        "sort": "stars",
        "order": "desc",
        "per_page": 5
    }

    try:
        response = requests.get(
            url,
            params=params,
            timeout=10
        )

    except requests.RequestException:
        return "Unable to connect to GitHub."

    if response.status_code != 200:
        return f"GitHub API error: {response.status_code}"

    data = response.json()

    if "items" not in data or not data["items"]:
        return f'No GitHub repositories found for "{query}".'

    result = f'GitHub results for "{query}":\n\n'

    for i, repo in enumerate(data["items"], start=1):

        name = repo["full_name"]
        description = repo["description"] or "No description"
        stars = repo["stargazers_count"]
        language = repo["language"] or "Not specified"
        repo_url = repo["html_url"]

        result += (
            f"{i}. {name}\n"
            f"   Description: {description}\n"
            f"   Stars: {stars}\n"
            f"   Language: {language}\n"
            f"   Link: {repo_url}\n\n"
        )

    return result