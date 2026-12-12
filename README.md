# CST1510_cw2
# COVID-19 Data Management and Analysis Application

## Project Overview

This project was developed as part of the CST1510 coursework at Middlesex University.

It is a Python-based application designed to manage, store, retrieve and explore COVID-19 data through an interactive Streamlit interface.

The application combines database management, user authentication, data processing and AI integration.

## Key Features

- **User Registration and Login:** Allows users to register and log in.
- **Password Security:** Uses bcrypt to hash passwords.
- **SQLite Database:** Stores user information and COVID-19 records.
- **Data Management:** Loads CSV data into SQLite and retrieves records using pandas.
- **Interactive Dashboard:** Displays COVID-19 records using Streamlit.
- **Object-Oriented Programming:** Implements a CovidData class for database-related operations.
- **API Integration:** Retrieves external data using HTTP requests.
- **Exception Handling:** Handles API request errors.
- **AI Chatbot:** Integrates Groq for AI-powered conversations.

## Technologies Used

- Python
- Streamlit
- pandas
- SQLite
- bcrypt
- Requests
- Groq API

## Project Structure

- `main.py` - User registration and login interface.
- `app_model/db.py` - SQLite database connection.
- `app_model/users.py` - User authentication and password hashing.
- `app_model/records.py` - CSV loading, data retrieval and CovidData class.
- `app_model/load_data.py` - Data-loading functionality.
- `pages/1_Data.py` - COVID-19 data dashboard.
- `DATA/` - Dataset and database storage.

## Running the Application

1. Download or clone the repository.
2. Open the project folder in VS Code.
3. Create and activate a Python virtual environment.
4. Install the required Python dependencies.
5. Configure any required API credentials securely.
6. Run the application:

    streamlit run main.py

## Security

The application uses bcrypt for password hashing and SQLite for database storage.

API credentials should be stored securely and must not be uploaded to GitHub.

## Academic Information

**Module:** CST1510  
**University:** Middlesex University  
**Student:** Aisha Ahmed

## Project Purpose

This project demonstrates practical Python programming skills, including database connectivity, data processing, object-oriented programming, user authentication, exception handling and application development using Streamlit.