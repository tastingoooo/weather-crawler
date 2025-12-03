# Project Context

## Purpose

Agricultural weather data crawler that fetches weekly weather forecasts from Taiwan's Central Weather Administration (CWA) API and stores temperature information for different regions in Taiwan.

## Tech Stack

- Python 3.x
- requests - HTTP client for API calls
- pandas - Data manipulation and CSV export
- sqlite3 - Database storage
- JSON - Data format from CWA API

## Project Conventions

### Code Style

- UTF-8 encoding for all files (with BOM for CSV exports: utf-8-sig)
- Chinese comments and messages for user-facing output
- English for code identifiers (variables, functions)
- Snake_case for Python functions and variables
- Descriptive variable names (e.g., `max_temps`, `min_temps`)

### Architecture Patterns

- Single-file script architecture
- Functional approach with main entry point in `if __name__ == "__main__"`
- Sequential data processing: fetch → parse → save (CSV + SQLite)
- Error handling with try-except blocks for network and data parsing

### Testing Strategy

- Manual testing by running the script
- Visual verification of printed DataFrame output
- CSV file inspection for data correctness
- SQLite database query verification

### Git Workflow

- Not specified (single developer project)

## Domain Context

- Data source: Taiwan Central Weather Administration (CWA) Open Data API
- API endpoint: F-A0010-001 (Weekly Agricultural Weather Forecast)
- Geographic regions: 北部 (North), 中部 (Central), 南部 (South), 東北部 (Northeast), 東部 (East), 東南部 (Southeast)
- Temperature data: Daily max/min temperatures for 7-day forecast
- Valid time: Forecast starts from next day (validTime.startTime)

## Important Constraints

- API requires authorization token (CWB-74ABA257-63B3-4FED-962F-08CE3ADF83D7)
- Request timeout: 10 seconds
- Temperature values stored as REAL in SQLite
- Date format: YYYY-MM-DD (ISO format)
- JSON structure deeply nested: `cwaopendata.resources.resource.data.agrWeatherForecasts.weatherForecasts.location`

## External Dependencies

- CWA OpenData API: https://opendata.cwa.gov.tw/
- API authentication required
- Network connectivity required for data fetching
- No rate limiting implemented (consider if running frequently)
