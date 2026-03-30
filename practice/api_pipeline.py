from prefect import task, flow, get_run_logger
from datetime import datetime
import requests


@task(name="extract-data", retries=3, retry_delay_seconds=2)
def extract():
    url = "https://jsonplaceholder.typicode.com/users"
    response = requests.get(url)
    if response.status_code != 200:
        raise Exception("API request failed")
    return response.json()


@task(name="transform-data")
def transform(data):
    logger = get_run_logger()

    result = []

    for user in data:
        result.append({
            "id": user["id"],
            "name": user["name"],
            "email": user["email"]
        })
    logger.info(f"Processed total of {len(result)} users data")
    return result


@task(name="load-data")
def load(data):
    logger = get_run_logger()
    logger.info(f"Loaded {len(data)} records")
    for item in data:
        logger.info(f"Final result is: {item}")


@flow(name="etl-pipeline", flow_run_name=lambda: f"run-{datetime.now().strftime('%d-%m-%y_%H-%M-%S')}")
def api_pipeline():
    data = extract()
    transformed = transform(data)
    load(transformed)


if __name__ == "__main__":
    api_pipeline()
