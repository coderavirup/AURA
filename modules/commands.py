import os
import webbrowser


APPS = {
    "notepad": "notepad",
    "calculator": "calc",
    "edge": "start msedge",
    "chrome": "start chrome",
    "paint": "mspaint",
    "cmd": "cmd",
    "explorer": "explorer",
    "vscode": "code",
}


WEBSITES = {
    "youtube": "https://youtube.com",
    "google": "https://google.com",
    "github": "https://github.com",
    "chatgpt": "https://chatgpt.com",
    "gmail": "https://mail.google.com",
    "facebook": "https://facebook.com",
    "instagram": "https://instagram.com",
    "linkedin": "https://linkedin.com",
    "spotify": "https://open.spotify.com",
    "netflix": "https://netflix.com",
    "kaggle": "https://kaggle.com",
    "leetcode": "https://leetcode.com",
}


def execute_command(prompt):

    prompt = prompt.lower().strip()

    if not prompt.startswith("open "):
        return None

    item = prompt.replace(
        "open ",
        "",
        1
    ).strip()

    # ==========================================
    # OPEN WINDOWS APPLICATION
    # ==========================================

    if item in APPS:

        os.system(
            APPS[item]
        )

        return f"Opening {item.title()}..."

    # ==========================================
    # OPEN WEBSITE
    # ==========================================

    if item in WEBSITES:

        webbrowser.open(
            WEBSITES[item]
        )

        return f"Opening {item.title()}..."

    return None