<div align="center">

# COVID-19 Data Management and Analysis Application

**A Python and Streamlit web application for ingesting, storing, managing, and exploring country-level COVID-19 data.**

https://img.shields.io/badge/Python-3.11+-blue
https://img.shields.io/badge/Streamlit-Web_App-red
https://img.shields.io/badge/Database-SQLite-green
https://img.shields.io/badge/Testing-pytest-orange

<img src="docs/working.data.local.png" alt="COVID-19 Data Dashboard" width="800">

</div>

---

## About

This application helps students, analysts, and general users explore global COVID-19 statistics across countries and continents through an interactive web interface.

It solves the problem of manually inspecting raw API responses by automatically fetching, cleaning, and storing country-level data in a local SQLite database.

The application provides interactive data visualisation, full record management, secure user authentication, and AI-assisted questions and answers.

The dataset is sourced from the public [disease.sh COVID-19 API](https://disease.sh/).

---

## Features

### Secure User Authentication
- User registration and login.
- Password hashing using `bcrypt`.
- Password complexity validation.
- Password verification during login.

### COVID-19 Data Dashboard
- View COVID-19 statistics by country.
- Filter records by continent.
- Explore summary KPI metrics.
- Compare countries using interactive bar charts.
- Browse records in a data table.

### Database Management
- Store COVID-19 records in SQLite.
- Create new records.
- Read existing records.
- Update records.
- Delete records.
- Use parameterised SQL queries for database operations.

### AI Chat Assistant
- Ask questions about COVID-19 data.
- Receive AI-generated responses using the Groq API.
- Access the chatbot through the Streamlit interface.

### External Data Integration
- Retrieve country-level COVID-19 data from disease.sh.
- Clean and organise data using pandas.
- Save the cleaned dataset to `DATA/raw.csv`.
- Load records into the SQLite database.

---

## Tech Stack

| Component | Technology |
|---|---|
| Programming language | Python 3.11+ |
| Web framework | Streamlit |
| Database | SQLite |
| Data processing | pandas |
| API requests | requests |
| Password security | bcrypt |
| AI integration | Groq API |
| Automated testing | pytest |
| Version control | Git and GitHub |

---

## Getting Started

### Prerequisites

Before running the application, ensure the following are installed:

- Python 3.11 or later
- Git
- pip

### 1. Clone the Repository

Open a terminal and run:

```bash
git clone https://github.com/Aisha6504/CST1510_cw2.git
cd CST1510_cw2
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate the virtual environment.

**Windows PowerShell:**

```powershell
.\.venv\Scripts\Activate.ps1
```

**macOS/Linux:**

```bash
source .venv/bin/activate
```

### 3. Install Dependencies

Install the required Python packages:

```bash
pip install -r requirements.txt
```

### 4. Configure the AI API Key

The AI chatbot requires a Groq API key.

Create a file named `secrets.toml` inside the `.streamlit` folder.

Add the following setting:

```toml
AI_API_KEY = "YOUR_GROQ_API_KEY"
```

Replace `YOUR_GROQ_API_KEY` with your own Groq API key.

**Security note:** The actual `secrets.toml` file must not be uploaded to GitHub. It is excluded using `.gitignore`.

The application can still be explored without an API key, although the AI chatbot may not be available.

### 5. Fetch COVID-19 Data

Run:

```bash
python fetch_data.py
```

This retrieves COVID-19 data from the disease.sh API, processes the response, and saves the cleaned dataset to:

`DATA/raw.csv`

An internet connection is required when fetching data.

### 6. Load Data into SQLite

Run:

```bash
python load_data.py
```

This loads the cleaned COVID-19 dataset into the application's SQLite database.

### 7. Run the Application

Start the Streamlit application:

```bash
streamlit run main.py
```

Streamlit normally opens the application in a web browser at:

http://localhost:8501

Register a user account or sign in to explore the application.

---

## Project Structure

The repository is organised into separate files and folders to keep the application manageable.

| File / Folder | Purpose |
|---|---|
| `main.py` | Main Streamlit application entry point |
| `auth.py` | User authentication functionality |
| `fetch_data.py` | Retrieves and cleans external COVID-19 data |
| `load_data.py` | Loads the cleaned dataset into SQLite |
| `app_model/` | Python modules for application logic and data management |
| `pages/` | Streamlit pages for application features |
| `DATA/` | Stores the cleaned dataset and local application data |
| `tests/` | Automated tests for application functionality |
| `docs/` | Application screenshots |
| `requirements.txt` | Required Python dependencies |
| `.gitignore` | Excludes sensitive and unnecessary files |
| `README.md` | Project documentation and setup guide |

The project separates data collection, database operations, application functionality, and testing into different components.

---

## How to Use the Application

### 1. Register or Log In

Open the application and create a user account.

Existing users can log in using their registered credentials.

### 2. Explore COVID-19 Data

Navigate to the Data page to:

- View country-level COVID-19 statistics.
- Filter records by continent.
- Explore summary metrics.
- Compare countries using charts.
- View the data table.

### 3. Manage Records

Use the available database controls to:

- Add records.
- View records.
- Update existing records.
- Delete records.

### 4. Use the AI Chat Assistant

Navigate to the AI Chat page.

Enter a question about the COVID-19 dataset and submit it to receive an AI-generated response.

The chatbot requires a valid Groq API key and an internet connection.

---

## Testing

The application uses `pytest` for automated testing.

To run the tests, open a terminal in the project directory and execute:

```bash
python -m pytest tests/ -v
```

The `-v` option displays detailed information about each test.

The tests are intended to help verify application functionality, including data handling, authentication, and database operations.

Detailed testing methods, individual test results, and evaluation are documented in the accompanying technical report.

---

## Security

The application includes several security measures:

- **Password protection:** User passwords are hashed using `bcrypt` rather than stored as plain text.
- **SQL injection prevention:** Database operations use parameterised SQL queries.
- **API key protection:** The Groq API key is stored in Streamlit secrets.
- **Git protection:** Sensitive local files are excluded through `.gitignore`.

Users should never commit API keys, passwords, or private database files to a public repository.

---

## Screenshots

### COVID-19 Data Dashboard

<img src="docs/working.data.local.png" alt="COVID-19 Data Dashboard" width="800">

### User Login

<img src="docs/successlogin.pgn.png" alt="Successful User Login" width="800">

### AI Chat Assistant

<img src="docs/chat.storage.png" alt="AI Chat Assistant" width="800">

---

## Data Source

COVID-19 statistics are obtained from the publicly available disease.sh REST API.

Website: https://disease.sh/

The application retrieves country-level information and processes it using Python and pandas.

The displayed statistics depend on the data returned by the external API and should not be treated as live medical guidance.

---

## Academic Project

This application was developed as part of **CST1510 Coursework 2** at Middlesex University.

The project demonstrates practical Python programming skills, including:

- Object-oriented programming
- External API integration
- Data processing
- SQLite database management
- Web application development
- Authentication and security
- Automated testing

The accompanying technical report provides a detailed explanation of the program design, implementation, testing, and reflection.

---

## Author

**Aisha Ahmed**

Middlesex University

CST1510 Coursework 2

GitHub: https://github.com/Aisha6504

---