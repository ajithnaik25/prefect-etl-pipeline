from prefect import flow, task, get_run_logger
from datetime import datetime


@task(name="extract-data")
def extract():
    return [1, 2, 3, 4, 5]


@task(name="transform-data")
def transform(data):
    logger = get_run_logger()
    logger.info(f"Receive the data{data}")

    return data*2


@task(name="load-data")
def load(data):
    logger = get_run_logger()
    logger.info(f"Final result is: {data}")


@flow(name="etl-pipline", flow_run_name=lambda: f"run-{datetime.now().strftime('%d-%m-%y_ %H-%M-%S')}")
def etl_flow():
    data = extract()
    transformed = transform.map(data)
    load(transformed)


if __name__ == "__main__":
    etl_flow()
