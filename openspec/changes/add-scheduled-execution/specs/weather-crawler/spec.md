## ADDED Requirements

### Requirement: Scheduled Execution

The system SHALL support automatic scheduled execution of weather data fetching at configurable intervals.

#### Scenario: Daily scheduled execution

- **WHEN** user runs `python crawler.py --schedule daily`
- **THEN** the crawler executes once per day automatically
- **AND** continues running until stopped by user

#### Scenario: Hourly scheduled execution

- **WHEN** user runs `python crawler.py --schedule hourly`
- **THEN** the crawler executes once per hour automatically
- **AND** logs each execution timestamp

#### Scenario: Manual execution preserved

- **WHEN** user runs `python crawler.py` without arguments
- **THEN** the crawler executes once immediately
- **AND** exits after completion (existing behavior)

### Requirement: Execution Logging

The system SHALL log all scheduled execution attempts with timestamps and status.

#### Scenario: Successful execution logged

- **WHEN** scheduled execution completes successfully
- **THEN** log entry contains start time, end time, and "SUCCESS" status
- **AND** log includes number of records saved

#### Scenario: Failed execution logged

- **WHEN** scheduled execution fails due to network or parsing error
- **THEN** log entry contains start time, error message, and "FAILED" status
- **AND** scheduler continues running for next attempt

### Requirement: Graceful Shutdown

The system SHALL support graceful shutdown when user interrupts scheduled execution.

#### Scenario: SIGINT handling

- **WHEN** user presses Ctrl+C during scheduled execution
- **THEN** current execution completes if in progress
- **AND** scheduler stops and program exits cleanly
- **AND** log records the shutdown event
