# CO2 Emissions Explorer Dashboard 🌱

## Project Overview

The CO2 Emissions Explorer is an interactive dashboard developed using Python, Streamlit, Pandas and Plotly.

It allows users to explore CO2 emissions across different countries and regions from 2000 to 2022.

## Features

- Interactive region selection.
- Multiple country selection.
- Year range filtering.
- CO2 emissions per capita analysis.
- Total CO2 emissions analysis.
- KPI calculations.
- Interactive line chart.
- Country ranking bar chart.

## Dataset Information

Dataset: CO2 Emissions 2000–2022

Total Records: 345

Total Columns: 5

Countries: 15

Regions: 6

Year Range: 2000–2022

## Technologies Used

- Python
- Streamlit
- Pandas
- Plotly
- Jupyter Notebook

## Project Structure

```text
week10/
├── data/
│   └── co2_emissions.csv
├── lecture10_app.py
├── lecture10_notes.ipynb
├── requirements.txt
└── README.md
```

## Installation

Install the required dependencies:

```bash
python -m pip install -r requirements.txt
```

## Run the Application

Execute:

```bash
python -m streamlit run lecture10_app.py
```

Open the application:

http://localhost:8501

## Live Dashboard

[Open CO2 Emissions Explorer](https://yp52cpygavmapprga894oyo.streamlit.app/)

## Dashboard Components

1. Region Filter
2. Country Multiselect
3. Year Range Slider
4. Metric Selection
5. KPI Dashboard
6. CO2 Emissions Line Chart
7. Country Ranking Bar Chart

## Author

Mohammad Shariq Ali – Lecture 10: Filters & Interactivity