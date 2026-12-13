# DAB111 Group Project: Mall Customers Database & Web App

## Project Overview
This project collects customer demographic and spending data, processes it using Python, stores it in a SQLite database, and serves the records through an interactive Flask web application.

## Repository Structure
- `data collection/` - Raw dataset (`mall_customers.csv`).
- `data processing/` - Python script (`clean_data.py`) to clean and format the dataset.
- `database/` - Script (`create_db.py`) to build the SQLite database (`customers.db`) and populate the `customers` table.
- `website/` - Flask web application (`app.py`) and HTML templates (`index.html`, `about.html`, `data.html`).

## How to Run
1. Install the required packages:
   ```bash
   pip install -r requirements.txt