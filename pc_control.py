import os
import webbrowser
import datetime


def open_website(name: str):
    sites = {
        "youtube": "https://youtube.com",
        "google": "https://google.com",
        "github": "https://github.com",
        
    }
    url = sites.get(name)
    if url:
        webbrowser.open(url)
        return f"Opening {name}"
    return None


def open_app(name: str):
    apps = {
        "notepad": "notepad",       # Windows
        "calculator": "calc",       # Windows
    }
    cmd = apps.get(name)
    if cmd:
        os.system(cmd)
        return f"Opening {name}"
    return None


def get_time():
    now = datetime.datetime.now().strftime("%I:%M %p")
    return f"The time is {now}"


def get_date():
    today = datetime.datetime.now().strftime("%B %d, %Y")
    return f"Today's date is {today}"
