# Enterprise Python Automation – Weather Report Generator

## 1. Project Overview

The Automated Weather PDF Report Generator is a Python-based automation application that retrieves real-time weather information from the Open-Meteo API, processes the data, and generates professional PDF weather reports.

The application also supports automatic daily report generation using a scheduling system.

## 2. Features

- Fetches weather information using the Open-Meteo API.
- Searches for city coordinates automatically.
- Retrieves current weather conditions.
- Provides a 7-day weather forecast.
- Processes and organizes weather data.
- Generates downloadable PDF reports.
- Supports command-line execution.
- Supports automated daily scheduling.
- Includes automated unit tests.
- Uses logging for scheduled tasks.

## 3. Technologies Used

- Python
- Requests
- ReportLab
- APScheduler
- Argparse
- Pytest
- Open-Meteo API

## 4. Project Architecture

```text
User
 |
 v
Command Line Interface (CLI)
 |
 v
Weather API Module
 |
 v
Open-Meteo API
 |
 v
Weather Data Processor
 |
 v
PDF Report Generator
 |
 v
Reports Folder
```

The scheduler module runs the report generation process automatically at the configured time.

## 5. Project Structure

```text
Enterprise-Python-Automation/
|
|-- src/
|   |-- weather_automation/
|       |-- __init__.py
|       |-- api.py
|       |-- processor.py
|       |-- pdf_generator.py
|       |-- scheduler.py
|       |-- cli.py
|
|-- tests/
|   |-- __init__.py
|   |-- test_api.py
|   |-- test_processor.py
|
|-- reports/
|-- logs/
|-- pyproject.toml
|-- requirements.txt
|-- README.md
|-- .gitignore
```

## 6. Installation

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Move into the project directory:

```bash
cd Enterprise-Python-Automation
```

Create a virtual environment:

```bash
py -m venv venv
```

Activate it on Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

Install the project:

```bash
py -m pip install -e .
```

## 7. Usage

### Generate a weather report

```bash
weather-report generate --city Chennai
```

### Generate a report for another city

```bash
weather-report generate --city Mumbai
```

### Schedule automatic report generation

```bash
weather-report schedule --city Chennai --time 09:00
```

The scheduler runs daily at the specified time. Keep the application running for scheduled reports to be generated.

### View available commands

```bash
weather-report --help
```

## 8. Running Tests

Run the automated tests:

```bash
py -m pytest -v
```

The tests verify weather data processing and API response handling using mocked responses.

## 9. Output

The generated PDF weather reports are saved in the `reports/` directory.

Scheduled execution logs are saved in the `logs/` directory.

## 10. API Information

This project uses the Open-Meteo API.

Website: https://open-meteo.com/

No API key is required for the public API used by this project.

## 11. Future Improvements

- Add weather charts and graphs to PDF reports.
- Support multiple cities.
- Add email delivery of generated reports.
- Create a web dashboard.
- Add cloud-based scheduling.

## 12. Conclusion

This project demonstrates Python automation, API integration, data processing, PDF generation, command-line development, task scheduling, and automated testing in a single application.