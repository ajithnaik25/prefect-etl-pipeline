# Prefect ETL Pipeline

## Overview

This project demonstrates an end-to-end data pipeline using **Prefect**.

It extracts data from an API, transforms it, and stores it in a CSV file with proper logging, retries, and scheduling.

## Tech Stack

* Python
* Prefect (Workflow Orchestration)
* Pandas (Data Processing)
* Requests (API Calls)

## Pipeline Flow

Extract → Transform → Load

## Features

* ✅ API data ingestion
* ✅ Data transformation
* ✅ CSV data storage
* ✅ Task retries & error handling
* ✅ Logging with Prefect
* ✅ Scheduling using Prefect deployments
* ✅ Monitoring via Prefect UI

## How to Run

```bash
pip install -r requirements.txt
python -m flows.api_flow
```

## Scheduling

The pipeline can be scheduled using Prefect to run automatically at defined intervals.

## Output

Processed data is stored in:

```
data/output.csv
```

## Environment Variables

Create a `.env` file:

```
API_URL=https://jsonplaceholder.typicode.com/users
OUTPUT_PATH=data/output.csv
```

## Future Improvements

* Store data in database (PostgreSQL)
* Deploy on cloud (AWS/GCP)
* Add alerting system (Slack/Email)
* Containerization using Docker
