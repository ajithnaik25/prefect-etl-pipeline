from prefect import flow, task, get_run_logger


@task
def say_hello():
    logging = get_run_logger()
    logging.info("Hello Prefect")


@flow
def my_flow(name="learning"):
    logging = get_run_logger()
    logging.info("Flow Started")

    say_hello()

    logging.info("Flow Ended")


if __name__ == "__main__":
    my_flow()
