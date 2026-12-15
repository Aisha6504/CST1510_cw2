<div align="center">

# COVID-19 Data Management and Analysis Application

**A Python and Streamlit web application for ingesting, storing, managing, and exploring country-level COVID-19 data.**

[![Python](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/built%20with-Streamlit-ff4b4b.svg)](https://streamlit.io/)

[Live App](https://aisha-cst1510-cw2.streamlit.app/) · [Demo Video](https://link-to-video)

<img src="docs/working.data.local.png" alt="COVID-19 Data Dashboard" width="800">

</div>

---

## About

This application helps students, analysts, and general users explore global COVID-19 statistics across countries and continents through an interactive web interface. It solves the problem of manually inspecting raw API responses by automatically fetching, cleaning, and storing country-level data in a local SQLite database with full record management and AI-assisted Q&A. The dataset is sourced from the public [disease.sh COVID-19 API](https://disease.sh/).

## Features

- **Secure login** – registration and sign-in with `bcrypt`-hashed passwords and complexity validation
- **SQLite database** – full CRUD (`Create`, `Read`, `Update`, `Delete`) using parameterised queries
- **Data page** – continent filters, summary KPI metrics, bar charts, data table, and CRUD controls built with Streamlit
- **AI chat page** – ask questions about the COVID-19 data using the Groq API
- **External data** – fetched and cleaned automatically from the `disease.sh` REST API into `DATA/raw.csv` and SQLite

## Tech Stack

| Area | Tools |
|---|---|
| Language | Python 3.11+ |
| Web app | Streamlit |
| Database | SQLite (`DATA/app.db`) |
| Security | `bcrypt`, Streamlit secrets (`AI_API_KEY`) |
| Data | `pandas`, `requests` |
| AI | Groq API (`groq`) |
| Testing | `pytest` |

## Project Structure

| File / Folder | Purpose |
|---|---|
| `main.py` | Starts the Streamlit application |
| `auth.py` | Handles user authentication |
| `fetch_data.py` | Retrieves COVID-19 data |
| `load_data.py` | Loads data into SQLite |
| `app_model/` | Application logic and database operations |
| `pages/` | Streamlit application pages |
| `tests/` | Automated tests |

## Getting Started

**Prerequisites:** Python 3.11+ and Git.

```bash
git clone [https://github.com/Aisha6504/CST1510_cw2.git](https://github.com/Aisha6504/CST1510_cw2.git)
cd CST1510_cw2
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python fetch_data.py               # download and clean data into DATA/raw.csv
python load_data.py                # load cleaned data into SQLite
streamlit run main.py