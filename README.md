# Echoes

Echoes is a simple tool logging a history of music listened locally, and generating nicely designed statistics about artists, songs and genres for each year with a dashboard visualization.

## Description

Echoes logs an entry in a history database for every song listened locally through a player. Statistics are regularly exported for the current year, including top twenty-five lists of titles, artists and genres, among others. Those statistics are saved in JSON format in the `data/exports/` directory (automatically created if not existing), are then used to generate a nice dashboard visualization. The aim of this project is to have the opportunity to get statistics about some listening activity from local files using a player, without a streaming service.

## Status

**v0.2.0** - Stories & Translation \
Includes exportable stories and a dashboard available in English and French.

## Features

Echoes currently provides the following features:

- **Local History**: every song played in Apple Music is logged in a local SQLite database, without the need of any streaming service
- **Yearly Statistics**: computed for each year, from the history of any previous year
- **JSON Export**: statistics are saved as JSON files and refreshed regularly every day to stay up to date
- **Dashboard**: a React application to browse the statistics with navigation between years, top lists and a chart of the listening over months and days
- **Automation**: logging and export run automatically on a schedule once installed
- **Stories**: yearly statistics can be turned into exportable images with customizable design, color and font
- **Translation**: dashboard interface available in English and French

## Statistics

Available statistics saved in the JSON file for each year include the following:

| Category | Statistics |
| :------- | :--------- |
| **Top 25** | Titles, artists, albums and genres. |
| **Unique Counts** | Titles, artists, albums and genres. |
| **Summary** | Total, average daily and average monthly count and duration. |
| **Calendar** | Top artist, total count and total duration for each month and each day. |

Titles are ranked by number of listens, the others by total listening duration. Daily and monthly averages are computed over days and months with at least one listen.

## Project Structure

The project contains several files and directories, which are the following:

| Files | Description |
| :---- | :---------- |
| [`core/analyze.py`](core/analyze.py) | The Python module containing functions to create statistics from the history database. |
| [`core/database.py`](core/database.py) | The Python module containing functions to access the history database. |
| [`core/extract.py`](core/extract.py) | The Python script to extract statistics. |
| [`core/log.py`](core/log.py) | The Python script to log entries in the history database. |
| [`core/management.py`](core/management.py) | The Python module containing functions to manage the history database. |
| [`core/serialization.py`](core/serialization.py) | The Python module containing functions to serialize statistics in JSON format. |
| `data/history.db` | The history database file. |
| `data/exports/index.json` | The JSON files listing available years. |
| `data/exports/<year>.json` | The JSON files containing statistics for each year. |
| [`scripts/install.sh`](scripts/install.sh) | The bash script setting automations to log entries and export statistics. |
| [`scripts/run_tests.sh`](scripts/run_tests.sh) | The bash script running the test suite. |
| [`scripts/uninstall.sh`](scripts/uninstall.sh) | The bash script removing automations. |
| [`tests/`](tests/) | The test suite directory. |
| [`web/`](web/) | The React dashboard application for statistics visualization. |
| [`CHANGELOG.md`](CHANGELOG.md) | The markdown file listing the changes history of the project. |
| [`LICENSE`](LICENSE) | The text file defining the license of the project. |
| [`README.md`](README.md) | The markdown file introducting the project. |

## Prerequisites

Before installing Echoes, the following requirements must be met:

- **macOS** with the **Apple Music** application
- **Python 3.10** or later
- **Node.js** **20.19+**, **22.13+** or **24+**

The installed versions can be checked with:

```
$ python3 --version
$ node --version
$ npm --version
```

## Installation

In order to install Echoes, the two steps of this guide must be followed:

**1. Cloning the repository**

To use Echoes, this repository must be cloned locally, using the following command:

```
$ git clone https://github.com/gwendalminguy/tool-echoes.git
```

**2. Setting the configuration**

To let Echoes log an entry for each song listened in the history database, and export the statistics, two automations must be set, along with some configuration details. This can be achieved by launching the `install.sh` bash script, and must be done at the root of the Echoes directory, using these commands:

```
$ cd tool-echoes/
$ chmod u+x scripts/install.sh
$ ./scripts/install.sh
```

This will allow the execution on a regular schedule of `log.py` and `extract.py` scripts, and install dependencies. The statistics for the current year will regularly be exported as a JSON file in the `data/exports/` directory. The user might be prompted by the system to authorize the automations, to allow scripts execution.

<details>
	<summary><b>Manual Installation Procedure</b></summary>
<br>

If desired, this installation can also be achieved manually, using the `Crontab` utility (pre-installed on macOS), as follows:

```
$ crontab -e
```

This will invoke a text editor, in which the following lines must be written (paths must be changed to match the locations of python3, of `core/log.py` and of `core/extract.py` files):

```
* * * * * <path/to/python3> <path/to/tool-echoes/core/log.py>
0 */6 * * * <path/to/python3> <path/to/tool-echoes/core/extract.py>
```

One other command needs to be run, in order to let Echoes work. It will create the `data/exports/` directory:

```
$ mkdir -p data/exports
```
</details>

## Usage

In order to visualize the statistics, the following commands must be executed at the root of the Echoes directory:

```
$ cd web/
$ npm run dev
```

The following URL should then be copied into any web browser:

```
http://localhost:5173/
```

This will open the default web browser and display a dashboard with several statistics for the current year. Navigation to the previous/next year or card is possible using the arrow buttons at the top, in the navigation bar. Once done, the server needs to be shut down using Ctrl+C.

<details>
	<summary><b>Manual Statistics Update</b></summary>
<br>

Although the statistics are updated automatically every six hours, it be achieved manually using the following command:

```
$ ./core/extract.py [-y <year>]
```

### Year

If desired, the script can be launched to extract statistics for any previous year (as long as the history database contains matching entries). The desired year can then be chosen by calling it as a command-line argument with **-y** or **--year**, followed by the year itself.
</details>

## Uninstallation

```bash
$ ./scripts/uninstall.sh
```

## Limitations

At this time, Echoes is restricted to some limitations:

- only OS supported is macOS
- only player supported is Apple Music
- installation script must be launched outside of any container
- automations could be automatically  removed after an OS update
- songs that are less than one minute long might not be logged in the history
- songs played several times in a row are only logged once
