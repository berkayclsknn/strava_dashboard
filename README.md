# Strava Running Analytics Dashboard

A personal running analytics dashboard built with **Python, Streamlit, Pandas, Plotly, and the Strava API**.

The application retrieves recent Strava activities, processes running data, calculates useful performance metrics, and presents training trends through an interactive dashboard.

## Overview

I built this project to turn my own Strava activity history into a more focused running dashboard. Instead of only listing activities, the application processes the data into metrics and visualizations that make it easier to follow training volume, pace, and personal records.

## Features

- Connects to the Strava API using OAuth credentials
- Automatically refreshes the Strava access token
- Retrieves up to 100 recent activities
- Filters running activities from other activity types
- Calculates:
  - Total running distance
  - Total number of runs
  - Average pace
  - Longest run
  - Fastest recorded pace for runs over 1 km
- Separates treadmill and outdoor runs based on activity names
- Interactive Plotly visualizations for:
  - Distance per run
  - Cumulative training volume
  - Pace trend over time
- Expandable raw activity-data view
- Caches Strava API data for one hour to reduce unnecessary requests

## Tech Stack

- Python
- Streamlit
- Pandas
- Plotly
- Strava API
- stravalib
- python-dotenv
- OAuth 2.0

## Dashboard Metrics

The dashboard provides a quick season overview:

```text
Total Distance | Total Runs | Average Pace
```

It also highlights personal records such as:

- **Longest Distance**
- **Fastest Pace**

## Visualizations

### Distance per Run

A bar chart shows distance over time and distinguishes between:

- Outdoor runs
- Treadmill runs

### Cumulative Training Volume

An area chart tracks total accumulated running distance over time.

### Pace Trend

A time-series chart displays changes in running pace across activities.

Because lower `min/km` values represent faster running, the pace axis is reversed for easier interpretation.

## Getting Started

### Prerequisites

- Python 3.9+
- A Strava account
- A Strava API application

### Clone the repository

```bash
git clone https://github.com/berkayclsknn/strava_dashboard.git
cd strava_dashboard
```

### Install dependencies

```bash
pip install streamlit pandas plotly stravalib python-dotenv
```

## Strava API Setup

Create an application through the Strava API settings and obtain:

- Client ID
- Client Secret
- Refresh Token

Create a `.env` file in the project root:

```env
STRAVA_CLIENT_ID=your_client_id
STRAVA_CLIENT_SECRET=your_client_secret
STRAVA_REFRESH_TOKEN=your_refresh_token
```

> **Important:** Never commit `.env`, client secrets, access tokens, refresh tokens, or OAuth authorization codes to a public repository.

The main application uses the refresh token to request a fresh access token when the dashboard starts.

## Run the Dashboard

```bash
streamlit run app.py
```

Streamlit will display the local application URL in the terminal, typically:

```text
http://localhost:8501
```

## How It Works

```text
Strava API
    |
    v
stravalib
    |
    v
Activity retrieval
    |
    v
Pandas processing
    |
    +----> Running-only filtering
    +----> Distance conversion
    +----> Pace calculation
    +----> Personal-record calculation
    |
    v
Streamlit + Plotly Dashboard
```

### Data processing

For each activity, the application extracts:

- Date
- Activity name
- Activity type
- Distance
- Moving time

Distance is converted to kilometres and moving time to minutes. Running pace is calculated in minutes per kilometre.

### Activity classification

Activities containing `"treadmill"` in their names are classified as treadmill runs; other running activities are treated as outdoor runs.

### API caching

The Strava response is cached for **1 hour** with Streamlit to reduce repeated API calls during dashboard use.

## Project Files

```text
app.py
```

Main Streamlit application and analytics dashboard.

```text
strava_dashboard.py
```

Simple Strava API connectivity and activity-retrieval test.

```text
auth.py
```

OAuth token-exchange helper used during development.

Other helper scripts in the repository were used while configuring and troubleshooting authentication.

## Security

OAuth credentials should always be stored outside the source code.

Recommended practices:

- Keep credentials in `.env`
- Add `.env` to `.gitignore`
- Never commit authorization codes
- Never commit access or refresh tokens
- Rotate any credential that may have been publicly exposed

## What I Learned

This project gave me practical experience with:

- Consuming a real external REST API
- OAuth authentication and token refresh flows
- Data cleaning and transformation with Pandas
- Building interactive data applications with Streamlit
- Creating analytical visualizations with Plotly
- Turning raw activity data into meaningful performance metrics
- Managing API credentials with environment variables

## Possible Improvements

- Add date-range filters
- Support weekly and monthly summaries
- Add heart-rate, elevation, and cadence analytics
- Add training-load calculations
- Add race-distance personal records such as 5K and 10K
- Compare indoor and outdoor performance
- Add automatic deployment with Streamlit Community Cloud
- Add tests for metric calculations and API-data parsing

## Author

**Berkay Caliskan**  
Computer Science — University of Ottawa

[LinkedIn](https://www.linkedin.com/) · [GitHub](https://github.com/berkayclsknn)
