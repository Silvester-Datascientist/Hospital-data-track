# 🏥 Hospital Patient Analytics Dashboard

An interactive hospital analytics dashboard built with **Python, Streamlit, Pandas and Plotly**. It recreates the structure and core functionality of the supplied reference: sidebar filters, KPI metrics, department analysis, disease distribution, gender distribution and a searchable patient-records table.

## Dashboard features

- Filter by one or more hospital departments and genders.
- KPI cards for total patients, average age, treatment cost and recovery rate.
- Department-wise patient count bar chart.
- Patient disease distribution pie chart.
- Male vs female patient chart.
- Searchable patient records table.
- Download the filtered records as CSV.
- Responsive Streamlit layout with a dark theme.

## Preview metrics

The included synthetic dataset has 1,000 demo records and is designed to reproduce the headline figures in the reference dashboard: average age **44.3**, treatment cost **₹104,402,316**, and average recovery rate **79.2%**. Department and gender totals also follow the supplied charts.

> **Important:** This repository contains synthetic demonstration data only. It is not real hospital data and must not be used for clinical decisions. Do not upload identifiable patient information to a public GitHub repository.

## Run locally

1. Install Python 3.10 or newer.
2. Download or clone this repository.
3. Open a terminal in the project folder.
4. Create and activate a virtual environment (recommended):

   **Windows PowerShell**
   ```powershell
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

   **macOS/Linux**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

5. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
6. Start the dashboard:
   ```bash
   streamlit run app.py
   ```
7. Streamlit will open the app in your browser, usually at `http://localhost:8501`.

## Deploy free with Streamlit Community Cloud

1. Push this project to a **public GitHub repository**.
2. Sign in at [Streamlit Community Cloud](https://share.streamlit.io/) using GitHub.
3. Select **Create app** and choose your repository and branch.
4. Set the main file path to `app.py`.
5. Deploy. Streamlit installs the packages listed in `requirements.txt`.

## Project structure

```text
hospital-patient-analytics-dashboard/
├── app.py
├── generate_data.py
├── requirements.txt
├── README.md
├── .gitignore
└── data/
    └── hospital_patient_records.csv
```

## Dataset columns

`Patient_ID`, `Age`, `Gender`, `Department`, `Disease`, `Admission_Date`, `Stay_Days`, `Treatment_Cost`, `Recovery_Rate`, `Doctor`.

## Customization

- Edit the chart titles, colors and layout in `app.py`.
- Replace the demo CSV with an authorized, anonymized dataset using the same columns.
- If you replace the data, the KPI cards and charts recalculate automatically from the filtered rows.

## Built with

- Python
- Streamlit
- Pandas
- Plotly
- NumPy

---

Created as a portfolio data analytics project. If you build on it, update this section with your name and GitHub profile.
