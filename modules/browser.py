import webbrowser
from urllib.parse import quote


def browser_action(prompt):

    text = prompt.lower().strip()

    websites = {
        "google": "https://www.google.com",
        "youtube": "https://www.youtube.com",
        "github": "https://github.com",
        "chatgpt": "https://chatgpt.com",
        "gmail": "https://mail.google.com",
        "wikipedia": "https://www.wikipedia.org"
    }

    # Open website
    for name, url in websites.items():

        if f"open {name}" in text:
            webbrowser.open(url)
            return f"Opening {name.title()}."

    # Google search
    search_phrases = [
        "search google for",
        "search google",
        "search web for",
        "search web",
        "search internet for",
        "search internet",
        "google search for",
        "google search",
        "look up"
    ]

    for phrase in search_phrases:

        if phrase in text:

            query = text.replace(phrase, "").strip()

            if not query:
                return "What should I search for?"

            url = "https://www.google.com/search?q=" + quote(query)

            webbrowser.open(url)

            return f"Searching Google for: {query}"

    return None