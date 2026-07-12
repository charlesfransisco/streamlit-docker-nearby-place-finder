# Nearby Place Finder

A simple Streamlit application for finding nearby vending machines, ATMs,
restaurants, cafes, and hospitals based on the user's browser location.

## Features

- Get the user's location from the browser
- Search for different types of nearby places
- Display search results on a map
- Show distance and basic information for each place

## Technologies

- Python
- Streamlit
- OpenStreetMap and Overpass API
- Pandas
- Docker

## Run Locally

Install the dependencies:

```bash
pip install -r requirements.txt
```

Start the application:

```bash
streamlit run app.py
```

Then open `http://localhost:8501` in your browser and allow location access.

## Data Source

Place information is provided by OpenStreetMap through the Overpass API.

## License

This project is licensed under the MIT License.
