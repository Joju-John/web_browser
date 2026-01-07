# Gemini Browser

A lightweight, tabbed web browser built with Python and PyQt6.

## Features

- **Tabbed Browsing**: Open multiple websites in parallel.
- **Navigation Controls**: Back, Forward, Reload buttons, and a URL bar.
- **Browsing History**: Tracks visited pages with timestamps and titles. Use the "History" button to view past activity.
- **Persistent Sessions**: Cookies and local storage are saved, so you stay logged in to websites.
- **Modern Web Support**: Built on the Chromium-based QtWebEngine.

## Prerequisites

- Python 3.6+
- [PyQt6](https://pypi.org/project/PyQt6/)
- [PyQt6-WebEngine](https://pypi.org/project/PyQt6-WebEngine/)

## Installation

1.  Navigate to the project directory.
2.  Install the dependencies using `pip`:

    ```bash
    pip install -r requirements.txt
    ```

## Usage

To start the browser, run the `main.py` script:

```bash
python main.py
```

## Project Structure

- **`main.py`**: The application entry point. Sets up the application and persistent storage.
- **`browser_window.py`**: Defines the main window, including the tab widget, toolbar, and UI logic.
- **`web_engine.py`**: Custom implementation of the web view component.
- **`history_manager.py`**: Manages browsing history using a local SQLite database (`browser_history.db`).
