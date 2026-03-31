from prefect import flow
from tasks.extract import extract
from tasks.transform import transform
from tasks.load import load
from datetime import datetime


@flow(name="etl-pipeline", flow_run_name=lambda: f"run-{datetime.now().strftime('%d-%m-%y_%H-%M-%S')}")
def api_pipeline():
    data = extract()
    transformed = transform(data)
    load(transformed)


if __name__ == "__main__":
    api_pipeline()
