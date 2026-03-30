from prefect import task, flow, get_run_logger
from datetime import datetime


@task(name="Extract-data")
def extract():
    return [14, 2, 3, 4, 5]


counter = {"count": 0}


@task(name="Transform-data", retries=3, retry_delay_seconds=2)
def transform(data):
    logger = get_run_logger()
    logger.info(f"Received the data: {data}")

    counter["count"] += 1

    if counter["count"] < 2:
        raise ValueError("Temporary failuer!")

    result = [x*2 for x in data]
    return result


@task(name="Load-data")
def load(data):
    logger = get_run_logger()
    logger.info(f"Final result is: {data}")


@flow(name="etl-flow", flow_run_name=lambda: f"run-{datetime.now().strftime('%D-%M-%Y_%H-%M-%S')}")
def etl_flow():
    data = extract()
    transformer = transform(data)
    load(transformer)


if __name__ == "__main__":
    etl_flow()
