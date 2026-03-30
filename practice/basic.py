from prefect import flow, task, get_run_logger
from datetime import datetime


@task(name="extract-data")
def extract():
    return [1, 2, 3, 4, 5]


@task(name="transform-data")
def transform(data):
    logger = get_run_logger()
    logger.info(f"Received the {data}")

    result = [x*2 for x in data]
    return result


@task(name="load-data")
def load(data):
    logger = get_run_logger()
    logger.info(f"Result is: {data}")


@flow(name="basic-etl-pipiline", flow_run_name=lambda: f"run-{datetime.now().strftime('%d-%m-%y_%H-%M-%S')}")
def my_workflow():
    data = extract()
    transformed = transform(data)
    load(transformed)


if __name__ == "__main__":
    my_workflow()
