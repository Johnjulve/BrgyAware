# BrgyAware

  BrgyAware is a simple application designed for citizens to help improve their community by recording local issues. It allows users to record problems found within the area and also viewing latest concerns from others to help aid the official on acting which is needed to be fixed.


## Features

- Report issues with category, description, and photo upload
- Geotagging options on the submit form:
  - Type latitude/longitude manually
  - Click "Use my location" to use browser geolocation
  - Click "Pick on map" to select a point via Leaflet map
- Browse reports in a list with filtering and search
- Interactive map that shows reports and supports category filtering



## Quick start (Windows PowerShell)

```bash
# 1) Create and activate a virtual environment (Python 3.11+ recommended)
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# 2) Install dependencies
pip install -r BrgyAware/requirements.txt

# 3) Run migrations
python BrgyAware\manage.py migrate


# 5) Start the dev server
python BrgyAware\manage.py runserver
```

Open `http://127.0.0.1:8000/` in your browser.

## Project structure

- `BrgyAware/manage.py`: Django entry point
- `BrgyAware/brgyaware/`: project settings and URLs
- `BrgyAware/reports/`: app with models, views, URLs, templates
- `BrgyAware/templates/`: base and app templates
- `BrgyAware/static/`: static assets (CSS/JS)



