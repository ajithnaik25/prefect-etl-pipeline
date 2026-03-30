from prefect import flow, task, get_run_logger
import time


@task(name="transform-data1")
def transform1(data):
    result = [x*2 for x in data]
    return result


@task(name="Transform-data2")
def transform2(data):
    result = [x*3 for x in data]
    return result


@flow
def parallel_execution():
    data = [1, 2, 3]

    t1 = transform1(data)
    t2 = transform2(data)

    print(t1, t2)


if __name__ == "__main__":
    parallel_execution()
