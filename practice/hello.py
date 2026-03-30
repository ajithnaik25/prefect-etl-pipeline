from prefect import flow, get_run_logger


@flow
def my_first_flow():
    logging = get_run_logger()
    logging.info("Hello Prefect")


if __name__ == "__main__":
    my_first_flow()
