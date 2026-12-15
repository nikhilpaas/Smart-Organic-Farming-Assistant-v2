# Smart Organic Farming Assistant

A Flask-based organic farming decision support application for crop planning, soil analysis, composting, fertilizer guidance, weather awareness, irrigation advice, pest and disease support, and AI-style assistance.

## Features

- Smart landing page and dashboard
- Crop recommendation engine
- Soil health analyzer
- Organic fertilizer suggestions
- Compost making guides
- Pest assistant
- Plant disease assistance
- Weather forecast section
- Irrigation advisor
- Crop calendar
- Crop rotation planner
- AI assistant with rule-based fallback
- Knowledge hub and visual farming library

## Project structure

- app.py — Flask application entry point
- config.py — application configuration
- data/ — structured farming datasets
- routes/ — optional blueprint package
- services/ — recommendation and logic services
- templates/ — HTML pages for the UI
- static/ — CSS and JS assets
- tests/ — verification tests

## Run locally

1. Open a terminal in the project folder.
2. Install dependencies:
   python -m pip install -r requirements.txt
3. Start the app:
   python app.py
4. Open the browser at:
   http://127.0.0.1:5000

## Verification

The included test suite validates the app homepage and crop recommendation flow.

## Notes

- The app uses demo data and rule-based logic so it works without external APIs.
- Recommendations are educational and should be interpreted as farming support rather than guaranteed agronomic prescriptions.
