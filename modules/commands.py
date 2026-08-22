import os
import webbrowser
import subprocess


# =========================================================
# WINDOWS APPLICATIONS
# =========================================================

APPS = {
    "notepad": "notepad.exe",
    "calculator": "calc.exe",
    "calc": "calc.exe",
    "edge": "msedge.exe",
    "chrome": "chrome.exe",
    "paint": "mspaint.exe",
    "cmd": "cmd.exe",
    "explorer": "explorer.exe",
    "file explorer": "explorer.exe",
    "vscode": "code.exe",
    "vs code": "code.exe",
}


# =========================================================
# WEBSITES
# =========================================================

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


# =========================================================
# COMMAND DETECTION
# =========================================================

def execute_command(prompt):

    if not prompt:
        return None

    prompt = prompt.lower().strip()

    # -----------------------------------------------------
    # ACCEPT DIFFERENT COMMAND STYLES
    # -----------------------------------------------------

    command_prefixes = [
        "open ",
        "launch ",
        "start ",
    ]

    item = None

    for prefix in command_prefixes:

        if prompt.startswith(prefix):

            item = prompt[len(prefix):].strip()

            break

    if not item:
        return None


    # -----------------------------------------------------
    # OPEN WINDOWS APPLICATION
    # -----------------------------------------------------

    if item in APPS:

        try:

            subprocess.Popen(
                APPS[item],
                shell=True
            )

            return f"Opening {item.title()}..."

        except Exception as error:

            return f"Couldn't open {item.title()}: {error}"


    # -----------------------------------------------------
    # OPEN WEBSITE
    # -----------------------------------------------------

    if item in WEBSITES:

        try:

            webbrowser.open(
                WEBSITES[item]
            )

            return f"Opening {item.title()}..."

        except Exception as error:

            return f"Couldn't open {item.title()}: {error}"


    return None