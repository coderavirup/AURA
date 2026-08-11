import os

from modules.commands import execute_command
from modules.chat import ask_ai
from modules.youtube import youtube_search
from modules.weather import get_weather
from modules.browser import browser_action
from modules.files import list_files
from modules.github import github_search
from modules.calculator import calculate
from modules.task_manager import process_task_request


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


def process(prompt):

    text = prompt.lower().strip()

    # ==========================================
    # MULTI-STEP TASKS
    # ==========================================

    multi_step_words = [
        " and ",
        " then ",
        " after that ",
        " followed by "
    ]

    if any(
        word in text
        for word in multi_step_words
    ):

        result = process_task_request(
            prompt
        )

        if result:
            return result

    # ==========================================
    # DIRECT COMMANDS
    # ==========================================

    command = execute_command(prompt)

    if command:
        return command

    # ==========================================
    # CALCULATOR
    # ==========================================

    calculator_phrases = [
        "calculate ",
        "compute ",
        "solve "
    ]

    if any(
        text.startswith(word)
        for word in calculator_phrases
    ):

        expression = text

        expression = expression.replace(
            "calculate ",
            "",
            1
        )

        expression = expression.replace(
            "compute ",
            "",
            1
        )

        expression = expression.replace(
            "solve ",
            "",
            1
        )

        expression = expression.strip()

        if expression:

            return calculate(
                expression
            )

        return "Please provide a calculation."

    # ==========================================
    # BROWSER
    # ==========================================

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

    # ==========================================
    # GITHUB
    # ==========================================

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
            "github"
        ]

        for phrase in phrases:

            query = query.replace(
                phrase,
                ""
            )

        query = query.strip()

        if query:

            return github_search(
                query
            )

        return (
            "Please tell me what "
            "you want to search on GitHub."
        )

    # ==========================================
    # FILES
    # ==========================================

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

        folder = (
            text
            .replace(
                "list files in",
                ""
            )
            .replace(
                "list files",
                ""
            )
            .replace(
                "show files in",
                ""
            )
            .replace(
                "show files",
                ""
            )
            .replace(
                "files in",
                ""
            )
            .strip()
        )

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

    # ==========================================
    # YOUTUBE
    # ==========================================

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
            "search on youtube",
            "youtube",
            "suggest me some videos",
            "suggest some videos",
            "recommend some videos",
            "recommend videos",
            "i want to learn",
            "i want to study",
            "teach me",
            "learn",
            "study"
        ]

        for phrase in phrases:

            query = query.replace(
                phrase,
                ""
            )

        query = query.strip()

        if query:

            return youtube_search(
                query
            )

        return (
            "Please tell me what "
            "you want to search on YouTube."
        )

    # ==========================================
    # WEATHER
    # ==========================================

    if (
        "weather" in text
        or
        "temperature" in text
    ):

        location = text

        location = location.replace(
            "what is the weather in",
            ""
        )

        location = location.replace(
            "what is the weather",
            ""
        )

        location = location.replace(
            "weather in",
            ""
        )

        location = location.replace(
            "weather",
            ""
        )

        location = location.strip()

        if location:

            return get_weather(
                location
            )

        return "Please tell me the city."

    # ==========================================
    # NORMAL AI CHAT
    # ==========================================

    return ask_ai(
        prompt
    )