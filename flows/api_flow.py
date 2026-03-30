from prefect import flow
from tasks.extract import extract
from tasks.transform import transform
from tasks.load import load


@flow(name="etl-pipeline")
def api_pipeline():
    data = extract()
    transformed = transform(data)
    load(transformed)


if __name__ == "__main__":
    api_pipeline()
