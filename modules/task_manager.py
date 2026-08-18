import os
import webbrowser
from urllib.parse import quote

from modules.youtube import youtube_search
from modules.github import github_search
from modules.weather import get_weather
from modules.files import list_files
from modules.calculator import calculate
from modules.commands import execute_command


# =========================================================
# GOOGLE SEARCH
# =========================================================

def google_search(query):

    query = query.strip()

    if not query:

        return "What should I search for?"

    url = (
        "https://www.google.com/search?q="
        + quote(query)
    )

    webbrowser.open(
        url
    )

    return (
        f"Searching Google for: {query}"
    )


# =========================================================
# YOUTUBE SEARCH
# =========================================================

def search_youtube(query):

    query = query.strip()

    if not query:

        return (
            "Please tell me what to "
            "search on YouTube."
        )

    return youtube_search(
        query
    )


# =========================================================
# GITHUB SEARCH
# =========================================================

def search_github(query):

    query = query.strip()

    if not query:

        return (
            "Please tell me what to "
            "search on GitHub."
        )

    return github_search(
        query
    )


# =========================================================
# WEATHER
# =========================================================

def search_weather(location):

    location = location.strip()

    if not location:

        return "Please tell me the city."

    return get_weather(
        location
    )


# =========================================================
# CALCULATOR
# =========================================================

def use_calculator(expression):

    expression = expression.strip()

    if not expression:

        return "Please provide a calculation."

    return calculate(
        expression
    )


# =========================================================
# FILE SYSTEM
# =========================================================

def get_folder_path(folder):

    folder = folder.lower().strip()

    home = os.path.expanduser(
        "~"
    )

    if folder in [
        "",
        "desktop"
    ]:

        possible_paths = [

            os.path.join(
                home,
                "Desktop"
            ),

            os.path.join(
                home,
                "OneDrive",
                "Desktop"
            )
        ]

        for path in possible_paths:

            if os.path.exists(path):

                return path

        return None

    if folder == "downloads":

        return os.path.join(
            home,
            "Downloads"
        )

    if folder == "documents":

        return os.path.join(
            home,
            "Documents"
        )

    return folder


def list_folder(folder):

    path = get_folder_path(
        folder
    )

    if not path:

        return (
            "Desktop folder not found."
        )

    return list_files(
        path
    )


# =========================================================
# CLEAN QUERY
# =========================================================

def clean_query(
    text,
    phrases
):

    query = text.lower().strip()

    for phrase in phrases:

        if query.startswith(
            phrase
        ):

            query = query[
                len(phrase):
            ].strip()

            break

    return " ".join(
        query.split()
    )


# =========================================================
# SINGLE TASK
# =========================================================

def execute_task(task):

    if not task:

        return None

    task = task.strip()

    text = task.lower().strip()

    # =====================================================
    # OPEN COMMAND
    # =====================================================

    result = execute_command(
        task
    )

    if result:

        return result

    # =====================================================
    # GOOGLE
    # =====================================================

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

        if text.startswith(
            phrase
        ):

            query = clean_query(
                text,
                [phrase]
            )

            return google_search(
                query
            )

    # =====================================================
    # YOUTUBE DIRECT SEARCH
    # =====================================================

    youtube_search_phrases = [

        "search youtube for",
        "search youtube",
        "search on youtube",
        "youtube search for",
        "youtube search"
    ]

    for phrase in youtube_search_phrases:

        if text.startswith(
            phrase
        ):

            query = clean_query(
                text,
                [phrase]
            )

            return search_youtube(
                query
            )

    # =====================================================
    # YOUTUBE RECOMMENDATIONS
    # =====================================================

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

        query = text

        for phrase in phrases:

            query = query.replace(
                phrase,
                ""
            )

        query = " ".join(
            query.split()
        )

        if query:

            return search_youtube(
                query
            )

        return (
            "Please tell me what "
            "you want to learn."
        )

    # =====================================================
    # GITHUB
    # =====================================================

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

        query = text

        for phrase in phrases:

            query = query.replace(
                phrase,
                ""
            )

        query = " ".join(
            query.split()
        )

        if query:

            return search_github(
                query
            )

        return (
            "Please tell me what "
            "you want to search on GitHub."
        )

    # =====================================================
    # WEATHER
    # =====================================================

    if (
        "weather" in text
        or
        "temperature" in text
    ):

        phrases = [

            "what is the weather in",
            "what is the weather at",
            "what's the weather in",
            "what's the weather at",
            "weather in",
            "weather at",
            "weather"
        ]

        location = text

        for phrase in phrases:

            location = location.replace(
                phrase,
                ""
            )

        location = " ".join(
            location.split()
        )

        return search_weather(
            location
        )

    # =====================================================
    # CALCULATOR
    # =====================================================

    calculator_words = [

        "calculate",
        "compute",
        "solve"
    ]

    for word in calculator_words:

        if text.startswith(
            word
        ):

            expression = text[
                len(word):
            ].strip()

            return use_calculator(
                expression
            )

    # =====================================================
    # FILES
    # =====================================================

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

        phrases = [

            "list files in",
            "list files",
            "show files in",
            "show files",
            "files in"
        ]

        for phrase in phrases:

            folder = folder.replace(
                phrase,
                ""
            )

        folder = " ".join(
            folder.split()
        )

        return list_folder(
            folder
        )

    return None


# =========================================================
# SMART TASK SPLITTER
# =========================================================

def split_tasks(prompt):

    if not prompt:

        return []

    text = prompt.strip()

    lower_text = text.lower()

    # =====================================================
    # OPEN YOUTUBE + SEARCH
    # =====================================================

    youtube_markers = [

        "open youtube and search for ",
        "open youtube and search ",
        "open youtube then search for ",
        "open youtube then search "
    ]

    for marker in youtube_markers:

        if lower_text.startswith(
            marker
        ):

            query = text[
                len(marker):
            ].strip()

            if query:

                return [

                    "open youtube",

                    "search youtube for "
                    + query
                ]

    # =====================================================
    # OPEN GOOGLE + SEARCH
    # =====================================================

    google_markers = [

        "open google and search for ",
        "open google and search ",
        "open google then search for ",
        "open google then search "
    ]

    for marker in google_markers:

        if lower_text.startswith(
            marker
        ):

            query = text[
                len(marker):
            ].strip()

            if query:

                return [

                    "open google",

                    "search google for "
                    + query
                ]

    # =====================================================
    # YOUTUBE + GITHUB
    # =====================================================

    if (
        "youtube" in lower_text
        and
        "github" in lower_text
    ):

        youtube_index = lower_text.find(
            "youtube"
        )

        github_index = lower_text.find(
            "github"
        )

        if youtube_index < github_index:

            first = text[
                :github_index
            ].strip()

            second = text[
                github_index:
            ].strip()

        else:

            first = text[
                :youtube_index
            ].strip()

            second = text[
                youtube_index:
            ].strip()

        # Remove connector from the second task.
        connectors = [

            " and ",
            " then ",
            " after that ",
            " followed by "
        ]

        for connector in connectors:

            index = second.lower().find(
                connector
            )

            if index != -1:

                second = second[
                    index + len(connector):
                ].strip()

                break

        # Determine first task.
        if "youtube" in first.lower():

            first = (
                "search youtube for "
                + first.replace(
                    "youtube",
                    "",
                    1
                ).strip()
            )

        else:

            first = (
                "search github for "
                + first.replace(
                    "github",
                    "",
                    1
                ).strip()
            )

        # Determine second task.
        if "github" in second.lower():

            second = (
                "search github for "
                + second.replace(
                    "github",
                    "",
                    1
                ).strip()
            )

        else:

            second = (
                "search youtube for "
                + second.replace(
                    "youtube",
                    "",
                    1
                ).strip()
            )

        return [
            first,
            second
        ]

    # =====================================================
    # OPEN + SEARCH
    # =====================================================

    search_markers = [

        " and search for ",
        " and search ",
        " and google search for ",
        " and google search ",
        " then search for ",
        " then search ",
        " then google search for ",
        " then google search "
    ]

    for marker in search_markers:

        index = lower_text.find(
            marker
        )

        if index == -1:

            continue

        first = text[
            :index
        ].strip()

        second = text[
            index + len(marker):
        ].strip()

        if not first or not second:

            continue

        if "youtube" in first.lower():

            second = (
                "search youtube for "
                + second
            )

        elif "github" in first.lower():

            second = (
                "search github for "
                + second
            )

        else:

            second = (
                "search google for "
                + second
            )

        return [
            first,
            second
        ]

    # =====================================================
    # GENERAL SEQUENTIAL COMMANDS
    # =====================================================

    separators = [

        " and then ",
        " then ",
        " after that ",
        " followed by "
    ]

    for separator in separators:

        if separator not in lower_text:

            continue

        parts = lower_text.split(
            separator
        )

        tasks = []

        for part in parts:

            part = part.strip()

            if part:

                tasks.append(
                    part
                )

        if len(tasks) > 1:

            return tasks

    return [
        text
    ]


# =========================================================
# EXECUTE MULTIPLE TASKS
# =========================================================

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

        return (
            "I couldn't complete "
            "the requested tasks."
        )

    # -----------------------------------------------------
    # IMPORTANT
    # -----------------------------------------------------
    #
    # Do NOT add:
    #
    # Task 1:
    # Task 2:
    #
    # The UI should receive the actual tool results
    # without exposing internal execution numbering.
    # -----------------------------------------------------

    return "\n\n".join(
        results
    )


# =========================================================
# MAIN ENTRY POINT
# =========================================================

def process_task_request(prompt):

    if not prompt:

        return (
            "Please tell me what "
            "you want me to do."
        )

    tasks = split_tasks(
        prompt
    )

    if not tasks:

        return (
            "I couldn't determine "
            "the tasks."
        )

    if len(tasks) == 1:

        result = execute_task(
            tasks[0]
        )

        if result:

            return result

        return None

    return execute_tasks(
        tasks
    )