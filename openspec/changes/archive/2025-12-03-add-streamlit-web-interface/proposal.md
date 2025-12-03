# Change: Add Streamlit Web Interface

## Why
Currently, temperature data is only viewable via CSV files or direct database queries. A web interface would provide an interactive, user-friendly way to visualize temperature information for all locations with filtering capabilities.

## What Changes
- Create new Streamlit web application (`app.py`)
- Add dropdown selector for location filtering
- Display temperature data in interactive table format
- Show data visualization (optional charts)
- Read data from SQLite database
- Add Streamlit as new dependency

## Impact
- Affected specs: New capability `web-interface`
- Affected code: New file `app.py` (no changes to existing `crawler.py`)
- New dependency: `streamlit`
- No breaking changes - crawler remains independent
