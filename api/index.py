"""Vercel serverless entry point for Untold Thornwick Tales.

Vercel runs this file as a Python function. It simply exposes the
existing Flask app from story_engine.server, so the deployed site
uses the exact same engine and API as a local run. Nothing about
the game logic changes.
"""
from story_engine.server import app
