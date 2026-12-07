# Changelog

This document tracks the history for notable changes to **Echoes**.

## [0.1.1] - 2026-12-07

Maintenance release improving the installation, the robustness of the scripts and the code structure.

### Added

- Database module to centralize access to the history database
- Atomic writing of exported files, so that the dashboard never reads a partially written file

### Changed

- Analyze and management modules now rely on the database module, with parameterized SQL queries
- File `index.json` is now rebuilt from the yearly files in `data/exports/` instead of being updated incrementally
- Improved `show_statistics` output formatting, now including albums

### Fixed

- Installation script now creates the crontab when none exists, and no longer duplicates automations when launched again
- Scripts now use `#!/usr/bin/env python3`, so they run with the user's Python instead of the system one
- Statistics export no longer requires Python 3.12 or later (invalid syntax in `show_statistics`)
- Listening retrieval no longer launches Apple Music when it is closed, and cannot block indefinitely
- Function `total_unique_albums` now counts distinct album and artist pairs (consistently with `top_albums`)
- An invalid `index.json` is no longer silently replaced by an empty list of years

## [0.1.0] - 2026-12-05

Initial release of **Echoes**, a tool to log a history of music listened locally and visualize statistics through a dashboard.

### Features

- **Listening History**: a `log.py` script retrieves the track currently playing in Apple Music (through AppleScript) and logs it in a local SQLite database (`data/history.db`)
- **Statistics Extraction**: a `extract.py` script computes yearly statistics from the history database, with an optional `--year` / `-y` argument to process any previous year:
    - top 25 titles, artists, albums and genres
    - total unique titles, artists, albums and genres counts
    - average daily, average monthly and total counts and durations
    - top artist, total count and total duration for each month and each day
- **JSON Export**: statistics are saved in `data/exports/<year>.json`, with an `index.json` listing the available years, and copied to `web/public/exports/`
- **Dashboard**: a React application (`web/`) visualizing the statistics, with navigation between years and cards
- **Automation**: a `install.sh` script sets up the scheduled execution of `log.py` (every minute) and `extract.py` (every six hours) with crontab, and installs dependencies (a manual installation procedure is also possible)

### Known Limitations

- Only macOS is supported
- Only Apple Music is supported as a player
- Installation script should be launched outside of any container
- Automations may be removed after an OS update
- Songs shorter than one minute might not be logged
- Songs played several times in a row are only logged once
