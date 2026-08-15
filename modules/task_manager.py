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
# TOOL: GOOGLE SEARCH
# =========================================================

def google_search(query):

    query = query.strip()

    if not query:
        return "What should I search for?"

    url = (
        "https://www.google.com/search?q="
        + quote(query)
    )

    webbrowser.open(url)

    return f"Searching Google for: {query}"


# =========================================================
# TOOL: YOUTUBE SEARCH
# =========================================================

def search_youtube(query):

    query = query.strip()

    if not query:
        return "Please tell me what to search on YouTube."

    return youtube_search(query)


# =========================================================
# TOOL: GITHUB SEARCH
# =========================================================

def search_github(query):

    query = query.strip()

    if not query:
        return "Please tell me what to search on GitHub."

    return github_search(query)


# =========================================================
# TOOL: WEATHER
# =========================================================

def search_weather(location):

    location = location.strip()

    if not location:
        return "Please tell me the city."

    return get_weather(location)


# =========================================================
# TOOL: CALCULATOR
# =========================================================

def use_calculator(expression):

    expression = expression.strip()

    if not expression:
        return "Please provide a calculation."

    return calculate(expression)


# =========================================================
# TOOL: FILE SYSTEM
# =========================================================

def get_folder_path(folder):

    folder = folder.lower().strip()

    home = os.path.expanduser("~")

    if folder in ["", "desktop"]:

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

    path = get_folder_path(folder)

    if not path:
        return "Desktop folder not found."

    return list_files(path)


# =========================================================
# TASK NORMALIZATION
# =========================================================

def clean_query(text, phrases):

    query = text.lower().strip()

    for phrase in phrases:

        if query.startswith(phrase):

            query = query[
                len(phrase):
            ].strip()

            break

    return " ".join(
        query.split()
    )


# =========================================================
# SINGLE TASK EXECUTION
# =========================================================

def execute_task(task):

    if not task:
        return "Empty task."

    task = task.strip()

    text = task.lower().strip()

    # -----------------------------------------------------
    # OPEN COMMAND
    # -----------------------------------------------------

    result = execute_command(task)

    if result:
        return result

    # -----------------------------------------------------
    # GOOGLE / WEB SEARCH
    # -----------------------------------------------------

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

            query = clean_query(
                text,
                [phrase]
            )

            return google_search(query)

    # -----------------------------------------------------
    # YOUTUBE DIRECT SEARCH
    # -----------------------------------------------------

    youtube_search_phrases = [

        "search youtube for",
        "search youtube",
        "search on youtube",
        "youtube search for",
        "youtube search"
    ]

    for phrase in youtube_search_phrases:

        if text.startswith(phrase):

            query = clean_query(
                text,
                [phrase]
            )

            return search_youtube(query)

    # -----------------------------------------------------
    # YOUTUBE RECOMMENDATIONS
    # -----------------------------------------------------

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

            return search_youtube(query)

        return (
            "Please tell me what "
            "you want to learn."
        )

    # -----------------------------------------------------
    # GITHUB
    # -----------------------------------------------------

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

            return search_github(query)

        return (
            "Please tell me what "
            "you want to search on GitHub."
        )

    # -----------------------------------------------------
    # WEATHER
    # -----------------------------------------------------

    if (
        "weather" in text
        or "temperature" in text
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

        return search_weather(location)

    # -----------------------------------------------------
    # CALCULATOR
    # -----------------------------------------------------

    calculator_words = [

        "calculate",
        "compute",
        "solve"
    ]

    for word in calculator_words:

        if text.startswith(word):

            expression = text[
                len(word):
            ].strip()

            return use_calculator(
                expression
            )

    # -----------------------------------------------------
    # FILES
    # -----------------------------------------------------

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

        return list_folder(folder)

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

        # -----------------------------------------------
        # YOUTUBE FIRST
        # -----------------------------------------------

        if youtube_index < github_index:

            first_part = text[
                :github_index
            ].strip()

            second_part = text[
                github_index:
            ].strip()

        # -----------------------------------------------
        # GITHUB FIRST
        # -----------------------------------------------

        else:

            first_part = text[
                :youtube_index
            ].strip()

            second_part = text[
                youtube_index:
            ].strip()

        # -----------------------------------------------
        # REMOVE CONNECTING WORDS
        # -----------------------------------------------

        connectors = [

            " and ",
            " then ",
            " after that ",
            " followed by "
        ]

        for connector in connectors:

            if connector in first_part.lower():

                index = first_part.lower().rfind(
                    connector
                )

                first_part = (
                    first_part[:index]
                    .strip()
                )

        for connector in connectors:

            if connector in second_part.lower():

                index = second_part.lower().find(
                    connector
                )

                second_part = (
                    second_part[
                        index + len(connector):
                    ]
                    .strip()
                )

        # -----------------------------------------------
        # ADD PROPER SEARCH COMMANDS
        # -----------------------------------------------

        if not first_part.lower().startswith(
            (
                "search youtube",
                "youtube",
                "search github",
                "github"
            )
        ):

            if youtube_index < github_index:

                first_part = (
                    "search youtube for "
                    + first_part
                )

            else:

                first_part = (
                    "search github for "
                    + first_part
                )

        if not second_part.lower().startswith(
            (
                "search youtube",
                "youtube",
                "search github",
                "github"
            )
        ):

            if youtube_index < github_index:

                second_part = (
                    "search github for "
                    + second_part
                )

            else:

                second_part = (
                    "search youtube for "
                    + second_part
                )

        return [
            first_part,
            second_part
        ]

    # =====================================================
    # GENERAL SEQUENTIAL TASKS
    # =====================================================

    separators = [

        " and then ",
        " then ",
        " after that ",
        " followed by "
    ]

    for separator in separators:

        if separator in lower_text:

            parts = lower_text.split(
                separator
            )

            tasks = []

            for part in parts:

                part = part.strip()

                if part:
                    tasks.append(part)

            if len(tasks) > 1:

                return tasks

    # =====================================================
    # SEARCH AFTER OPENING SOMETHING
    # =====================================================

    search_markers = [

        " and search for ",
        " and google search for ",
        " and search ",
        " and google search "
    ]

    for marker in search_markers:

        if marker in lower_text:

            index = lower_text.find(
                marker
            )

            first_task = text[
                :index
            ].strip()

            second_task = text[
                index + len(marker):
            ].strip()

            if (
                not first_task
                or
                not second_task
            ):
                continue

            if "youtube" in first_task.lower():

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

    # =====================================================
    # SINGLE TASK
    # =====================================================

    return [text]


# =========================================================
# EXECUTE MULTIPLE TASKS
# =========================================================

def execute_tasks(tasks):

    results = []

    for index, task in enumerate(
        tasks,
        start=1
    ):

        result = execute_task(
            task
        )

        if result:

            results.append(
                f"Task {index}: {result}"
            )

        else:

            results.append(
                f"Task {index}: "
                f"I couldn't complete this task."
            )

    if not results:

        return "No tasks were completed."

    return "\n\n".join(
        results
    )


# =========================================================
# MAIN TASK ENTRY POINT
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