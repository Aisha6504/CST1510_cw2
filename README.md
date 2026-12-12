# COVID-19 Data Management and Analysis Application (CST1510 CW2)

**Module:** CST1510  
**University:** Middlesex University  
**Student:** Aisha Ahmed

## Overview

A Python and Streamlit web application for ingesting, storing, managing, and exploring country-level COVID-19 data. The application provides user registration and login with `bcrypt` password hashing, an SQLite database with full CRUD operations, an interactive protected dashboard, automated tests, and a Groq-powered AI chat assistant.

## Project Structure

```text
CST1510_CW2/
├── main.py                         # Entry point: user registration and login page
├── fetch_data.py                   # Fetches and cleans COVID-19 data from disease.sh into DATA/raw.csv
├── load_data.py                    # Data-loading helper script
├── requirements.txt                # Python package dependencies
├── .gitignore                      # Excludes virtual environments, caches, and secrets
├── app_model/
│   ├── db.py                       # SQLite connection and table initialization
│   ├── schema.py                   # Users table schema helper
│   ├── users.py                    # Password validation, bcrypt hashing, registration, and login
│   └── records.py                  # CSV loading, CRUD queries, and CovidData class
├── pages/
│   ├── 1_Data.py                   # Protected dashboard: filters, metrics, charts, table, and CRUD forms
│   └── 2_CHAT_AI.py                # AI assistant chat interface using Groq
├── tests/
│   └── test_auth_and_records.py    # Automated pytest suite (8 tests)
└── DATA/
    ├── raw.csv                     # Cleaned external dataset
    └── app.db                      # SQLite database