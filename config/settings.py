"""
SETTINGS FILE
=============
This file stores all configuration for our project.
Instead of writing values in many places, we write them here ONCE.
If we need to change something, we change it in ONE place.
"""

# Helps us work with files and folders
import os

# Path helps us work with file paths
# Works on Windows, Mac, and Linux
from pathlib import Path

# load_dotenv reads the .env file
# It loads those values so we can use them
from dotenv import load_dotenv

# This line reads the .env file
# After this, we can access values like BROWSER, BASE_URL etc.
load_dotenv()


class Settings:
    # __file__ = this file (settings.py)
    # .parent = config folder
    # .parent.parent = project root folder
    BASE_DIR = Path(__file__).resolve().parent.parent

    # Path to screenshots folder
    # BASE_DIR / "screenshots" joins the paths
    SCREENSHOTS_DIR = BASE_DIR / "screenshots"
    DATA_DIR = BASE_DIR / "data"

    # Get BROWSER from .env file
    # If not found, use "chromium" as default
    # os.getenv("NAME", "default") reads environment variable
    BROWSER = os.getenv("BROWSER", "chromium")

    # os.getenv returns a string like "true" or "false"
    # .lower() converts to lowercase
    # == "true" checks if it equals "true"
    # Result is True or False (boolean)
    HEADLESS = os.getenv("HEADLESS", "true").lower() == "true"

    # os.getenv returns string "30000"
    # int() converts string to number 30000
    TIMEOUT = int(os.getenv("TIMEOUT", "30000"))

    BASE_URL = os.getenv("BASE_URL", "https://www.automationexercise.com/")

    # Screen size for the browser
    # Width and height in pixels
    VIEWPORT_WIDTH = 1920
    VIEWPORT_HEIGHT = 1080


settings = Settings()
