# web-interface Specification

## Purpose
TBD - created by archiving change add-streamlit-web-interface. Update Purpose after archive.
## Requirements
### Requirement: Location Dropdown Selector
The web interface SHALL provide a dropdown selector to filter temperature data by location.

#### Scenario: Select specific location
- **WHEN** user selects a location from dropdown (e.g., "北部地區")
- **THEN** display only temperature data for that location
- **AND** show all dates available for that location

#### Scenario: View all locations
- **WHEN** user selects "所有地區" (All Locations) option
- **THEN** display temperature data for all locations
- **AND** organize data by location and date

### Requirement: Temperature Data Display
The web interface SHALL display temperature information in a clear, tabular format.

#### Scenario: Display data table
- **WHEN** temperature data is loaded
- **THEN** show table with columns: Location, Date, Max Temperature, Min Temperature
- **AND** format temperatures with °C unit
- **AND** sort by date (newest first)

#### Scenario: Empty database handling
- **WHEN** no data exists in database
- **THEN** display message "尚無資料，請先執行爬蟲程式"
- **AND** provide instruction to run crawler

### Requirement: Data Refresh
The web interface SHALL allow users to refresh data from the database.

#### Scenario: Manual refresh
- **WHEN** user clicks refresh button
- **THEN** reload data from SQLite database
- **AND** update displayed table with latest data
- **AND** maintain current location filter selection

### Requirement: Data Visualization
The web interface SHALL provide visual representation of temperature trends.

#### Scenario: Temperature chart display
- **WHEN** location data is displayed
- **THEN** show line chart with dates on x-axis
- **AND** display max and min temperatures as separate lines
- **AND** label chart axes clearly in Chinese

