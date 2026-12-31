"""Starts the whole app: python run.py"""
from mumbai import app     # also loads app.py, ai_chat.py, auth.py and mumbai_theme.py
import pages               # shared header, price tools, history, maps, AI chat

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)  # debug=True for auto-reload on code changes