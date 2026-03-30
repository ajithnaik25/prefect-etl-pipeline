from prefect import flow, task
import time


@task
def process(x):
    time.sleep(2)
    return x*2


@flow
def mapping_flow():
    data = [1, 2, 3, 4, 5]
    result = process.map(data)
    final = [r.result() for r in result]
    print(final)


if __name__ == "__main__":
    mapping_flow()
