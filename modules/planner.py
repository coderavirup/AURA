import os

from modules.commands import execute_command
from modules.chat import ask_ai
from modules.youtube import youtube_search
from modules.weather import get_weather
from modules.browser import browser_action
from modules.files import list_files
from modules.github import github_search
from modules.calculator import calculate
from modules.agent import run_agent


# =========================================================
# DESKTOP PATH
# =========================================================

def get_desktop_path():

    possible_paths = [

        os.path.join(
            os.path.expanduser("~"),
            "Desktop"
        ),

        os.path.join(
            os.path.expanduser("~"),
            "OneDrive",
            "Desktop"
        )
    ]

    for path in possible_paths:

        if os.path.exists(path):
            return path

    return possible_paths[0]


# =========================================================
# MULTI-STEP DETECTION
# =========================================================

def is_multi_step_request(text):

    text = text.lower().strip()

    # These phrases strongly indicate sequential actions.
    strong_markers = [

        " and then ",
        " then ",
        " after that ",
        " followed by "
    ]

    if any(
        marker in text
        for marker in strong_markers
    ):
        return True

    # "and search" is also a strong multi-action pattern.
    search_markers = [

        " and search for ",
        " and search ",
        " and google search for ",
        " and google search "
    ]

    if any(
        marker in text
        for marker in search_markers
    ):
        return True

    # Explicit combinations of different services.
    services = []

    if "youtube" in text:
        services.append("youtube")

    if "github" in text:
        services.append("github")

    if (
        "google" in text
        or "web search" in text
        or "search the web" in text
    ):
        services.append("google")

    if "weather" in text:
        services.append("weather")

    # More than one service normally means more than one task.
    if len(services) >= 2:
        return True

    return False


# =========================================================
# MAIN PLANNER
# =========================================================

def process(prompt):

    if not prompt:
        return "Please tell me what you want me to do."

    text = prompt.lower().strip()

    # =====================================================
    # MULTI-STEP TASKS
    # =====================================================

    if is_multi_step_request(text):

        result = run_agent(
            prompt
        )

        if result:
            return result

    # =====================================================
    # DIRECT COMMANDS
    # =====================================================

    command = execute_command(
        prompt
    )

    if command:
        return command

    # =====================================================
    # CALCULATOR
    # =====================================================

    calculator_phrases = [

        "calculate ",
        "compute ",
        "solve "
    ]

    for phrase in calculator_phrases:

        if text.startswith(phrase):

            expression = text[
                len(phrase):
            ].strip()

            if expression:

                return calculate(
                    expression
                )

            return "Please provide a calculation."

    # =====================================================
    # BROWSER
    # =====================================================

    browser_words = [

        "open google",
        "open youtube",
        "open github",
        "open chatgpt",
        "open gmail",
        "open wikipedia",
        "search google",
        "search web",
        "search internet",
        "google search",
        "look up"
    ]

    if any(
        word in text
        for word in browser_words
    ):

        return browser_action(
            prompt
        )

    # =====================================================
    # GITHUB
    # =====================================================

    github_words = [

        "github",
        "git hub",
        "repository",
        "repositories",
        "repo",
        "repos"
    ]

    if any(
        word in text
        for word in github_words
    ):

        query = text

        phrases = [

            "search github for",
            "search github",
            "find github repositories for",
            "find github repository for",
            "find github repos for",
            "github repositories",
            "github repository",
            "github repos",
            "github repo",
            "git hub",
            "github"
        ]

        for phrase in phrases:

            query = query.replace(
                phrase,
                ""
            )

        query = " ".join(
            query.split()
        )

        if query:

            return github_search(
                query
            )

        return (
            "Please tell me what "
            "you want to search on GitHub."
        )

    # =====================================================
    # FILES
    # =====================================================

    file_words = [

        "list files",
        "show files",
        "files in",
        "list files in",
        "show files in"
    ]

    if any(
        word in text
        for word in file_words
    ):

        folder = text

        folder = folder.replace(
            "list files in",
            ""
        )

        folder = folder.replace(
            "list files",
            ""
        )

        folder = folder.replace(
            "show files in",
            ""
        )

        folder = folder.replace(
            "show files",
            ""
        )

        folder = folder.replace(
            "files in",
            ""
        )

        folder = folder.strip()

        if folder == "desktop":

            folder = get_desktop_path()

        elif folder == "documents":

            folder = os.path.join(
                os.path.expanduser("~"),
                "Documents"
            )

        elif folder == "downloads":

            folder = os.path.join(
                os.path.expanduser("~"),
                "Downloads"
            )

        elif folder == "":

            folder = get_desktop_path()

        return list_files(
            folder
        )

    # =====================================================
    # YOUTUBE
    # =====================================================

    youtube_words = [

        "youtube",
        "video",
        "videos",
        "watch",
        "tutorial",
        "course",
        "learn"
    ]

    learning_words = [

        "learn",
        "study",
        "tutorial",
        "course",
        "teach me",
        "want to learn",
        "want to study",
        "recommend videos",
        "suggest videos"
    ]

    if (
        any(
            word in text
            for word in youtube_words
        )
        or
        any(
            word in text
            for word in learning_words
        )
    ):

        query = text

        phrases = [

            "search youtube for",
            "search youtube",
            "search on youtube",
            "youtube search for",
            "youtube search",
            "suggest me some videos",
            "suggest some videos",
            "recommend some videos",
            "recommend videos",
            "find videos for",
            "find videos about",
            "show me videos for",
            "show me videos about",
            "i want to learn",
            "i want to study",
            "i want to watch",
            "teach me",
            "help me learn",
            "help me study",
            "learn",
            "study",
            "youtube"
        ]

        for phrase in phrases:

            query = query.replace(
                phrase,
                ""
            )

        query = " ".join(
            query.split()
        )

        if query:

            return youtube_search(
                query
            )

        return (
            "Please tell me what "
            "you want to search on YouTube."
        )

    # =====================================================
    # WEATHER
    # =====================================================

    if (
        "weather" in text
        or
        "temperature" in text
    ):

        location = text

        phrases = [

            "what is the weather in",
            "what is the weather at",
            "what's the weather in",
            "what's the weather at",
            "weather in",
            "weather at",
            "what is the temperature in",
            "temperature in",
            "weather"
        ]

        for phrase in phrases:

            location = location.replace(
                phrase,
                ""
            )

        location = " ".join(
            location.split()
        )

        if location:

            return get_weather(
                location
            )

        return "Please tell me the city."

    # =====================================================
    # NORMAL AI CHAT
    # =====================================================

    return ask_ai(
        prompt
    )