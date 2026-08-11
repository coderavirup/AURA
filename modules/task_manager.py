import os
import webbrowser
from urllib.parse import quote

from modules.browser import browser_action
from modules.youtube import youtube_search
from modules.github import github_search
from modules.weather import get_weather
from modules.files import list_files
from modules.calculator import calculate
from modules.commands import execute_command


def execute_task(task):

    task = task.strip()

    if not task:
        return "Empty task."

    text = task.lower().strip()

    # ==========================================
    # OPEN COMMAND
    # ==========================================

    result = execute_command(task)

    if result:
        return result

    # ==========================================
    # GOOGLE / WEB SEARCH
    # ==========================================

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

        if text.startswith(phrase):

            query = text.replace(
                phrase,
                "",
                1
            ).strip()

            if not query:
                return "What should I search for?"

            url = (
                "https://www.google.com/search?q="
                + quote(query)
            )

            webbrowser.open(url)

            return f"Searching Google for: {query}"

    # ==========================================
    # YOUTUBE SEARCH
    # ==========================================

    youtube_search_phrases = [
        "search youtube for",
        "search youtube",
        "search on youtube",
        "youtube search for",
        "youtube search"
    ]

    for phrase in youtube_search_phrases:

        if text.startswith(phrase):

            query = text.replace(
                phrase,
                "",
                1
            ).strip()

            if not query:

                return (
                    "Please tell me what "
                    "to search on YouTube."
                )

            # Open YouTube search directly
            url = (
                "https://www.youtube.com/results?search_query="
                + quote(query)
            )

            webbrowser.open(url)

            return (
                f"Searching YouTube for: "
                f"{query}"
            )

    # ==========================================
    # YOUTUBE VIDEO RECOMMENDATIONS
    # ==========================================

    youtube_words = [
        "video",
        "videos",
        "tutorial",
        "course",
        "courses",
        "learn",
        "study",
        "recommend",
        "suggest"
    ]

    if any(
        word in text
        for word in youtube_words
    ):

        query = text

        phrases = [
            "find videos for",
            "find videos about",
            "show me videos for",
            "show me videos about",
            "recommend videos for",
            "recommend videos about",
            "recommend videos",
            "suggest videos for",
            "suggest videos about",
            "suggest videos",
            "suggest some videos",
            "suggest me some videos",
            "i want to learn",
            "i want to study",
            "i want to watch",
            "teach me",
            "help me learn",
            "help me study",
            "learn",
            "study",
            "tutorial",
            "course"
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
            "you want to learn."
        )

    # ==========================================
    # GITHUB
    # ==========================================

    github_words = [
        "github",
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
            "find github repos",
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

    # ==========================================
    # WEATHER
    # ==========================================

    if (
        "weather" in text
        or "temperature" in text
    ):

        location = text

        phrases = [
            "what is the weather in",
            "what is the weather at",
            "what's the weather in",
            "what's the weather at",
            "weather in",
            "weather at",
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

    # ==========================================
    # CALCULATOR
    # ==========================================

    calculator_words = [
        "calculate",
        "compute",
        "solve"
    ]

    for word in calculator_words:

        if text.startswith(word):

            expression = text.replace(
                word,
                "",
                1
            ).strip()

            if expression:

                return calculate(
                    expression
                )

            return "Please provide a calculation."

    # ==========================================
    # FILES
    # ==========================================

    file_words = [
        "list files",
        "show files",
        "files in"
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

        folder = " ".join(
            folder.split()
        )

        if folder in [
            "",
            "desktop"
        ]:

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

                    return list_files(
                        path
                    )

            return "Desktop folder not found."

        if folder == "downloads":

            path = os.path.join(
                os.path.expanduser("~"),
                "Downloads"
            )

            return list_files(path)

        if folder == "documents":

            path = os.path.join(
                os.path.expanduser("~"),
                "Documents"
            )

            return list_files(path)

        return list_files(folder)

    return None


def split_tasks(prompt):

    text = prompt.strip()
    lower_text = text.lower()

    # ==========================================
    # AND THEN
    # ==========================================

    separators = [
        " and then ",
        " then ",
        " after that ",
        " followed by "
    ]

    for separator in separators:

        parts = lower_text.split(
            separator
        )

        if len(parts) > 1:

            tasks = []

            for part in parts:

                part = part.strip()

                if part:

                    tasks.append(part)

            if len(tasks) > 1:

                return tasks

    # ==========================================
    # OPEN X AND SEARCH FOR Y
    # ==========================================

    search_markers = [
        " and search for ",
        " and search ",
        " and google search for ",
        " and google search "
    ]

    for marker in search_markers:

        if marker in lower_text:

            index = lower_text.find(
                marker
            )

            first_task = text[:index].strip()

            second_task = text[
                index + len(marker):
            ].strip()

            if (
                first_task
                and second_task
            ):

                # Determine whether this is
                # Google or YouTube search

                if (
                    "youtube" in first_task.lower()
                    or
                    "youtube" in second_task.lower()
                ):

                    second_task = (
                        "search youtube for "
                        + second_task
                    )

                else:

                    second_task = (
                        "search google for "
                        + second_task
                    )

                return [
                    first_task,
                    second_task
                ]

    # ==========================================
    # OPEN X AND SEARCH Y
    # ==========================================

    if " and search " in lower_text:

        index = lower_text.find(
            " and search "
        )

        first_task = text[:index].strip()

        second_task = text[
            index + len(" and search "):
        ].strip()

        if (
            first_task
            and second_task
        ):

            second_task = (
                "search google for "
                + second_task
            )

            return [
                first_task,
                second_task
            ]

    return [text]


def execute_tasks(tasks):

    results = []

    for task in tasks:

        result = execute_task(
            task
        )

        if result:

            results.append(
                result
            )

    if not results:

        return "No tasks were completed."

    return "\n\n".join(
        results
    )


def process_task_request(prompt):

    tasks = split_tasks(
        prompt
    )

    if len(tasks) == 1:

        return execute_task(
            tasks[0]
        )

    return execute_tasks(
        tasks
    )