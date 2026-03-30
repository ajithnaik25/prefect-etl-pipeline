from prefect import flow, task, get_run_logger
from datetime import datetime


@task(name="extract-data")
def extract():
    return [1, 2, 3, 4, 5]


@task(name="transform-data", retries=3, retry_delay_seconds=2)
def transform(data):
    logger = get_run_logger()
    logger.info(f"Received the data: {data}")

    if 3 in data:
        raise ValueError("Simulated Failure")
    result = [x*2 for x in data]
    return result


@task(name="load-data")
def load(data):
    logger = get_run_logger()
    logger.info(f"Final result is: {data}")


@flow(name="etl_pipline", flow_run_name=lambda: f"run-{datetime.now().strftime('%D-%M-%Y_%H-%M-%S')}")
def etl_flow():
    data = extract()
    transformed = transform(data)
    load(transformed)


if __name__ == "__main__":
    etl_flow()
