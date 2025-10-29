from airflow.operators.python import get_current_context
from airflow.decorators import dag, task
from datetime import timedelta

from ct_dataopstools.alerts import task_failure_alert, task_success_alert
from ct_dataopstools.checkers import check_dataset, check_url

import pendulum

from scripts.template import func_log_today, func_log_hello_world

date_rod = "{{ next_ds_nodash }}"
ROD = "00"
MODEL = "modelo_exemplo"

default_args = {
    "on_failure_callback": task_failure_alert,
    "retry_delay": timedelta(minutes=5),
    "queue": 'master',
    "retries": 1,
}

@dag(
    dag_id="dag_template",
    start_date=pendulum.today("UTC").add(days=-1),
    schedule="@daily",
    tags=["template"],    
    catchup=False,
    default_args=default_args,
    on_success_callback=task_success_alert
)

def dag_template():
    
    @task
    def url_check():
        """
        Check if the target URL is reachable and responds correctly.
        """
        url = "https://example.com/arquivo.nc"
        return check_url(url)

    @task
    def log_today():
        """
        Log today's date to the console using the utility function.
        """
        return func_log_today()

    @task
    def log_hello_world():
        """
        Log a 'Hello World' message.
        """
        func_log_hello_world()

    @task
    def dataset_check(execution_date=None):
        """
        Run a dataset availability and structure check for the given date, ROD,
        and model using a static YAML configuration file.
        """
        context = get_current_context()
        execution_date = execution_date or context["ds_nodash"]
        return check_dataset(execution_date, ROD, MODEL, "/airflow/dags/ct-dag-template/statics/yaml_template.yaml")

    url_check() >> log_today() >> log_hello_world() >> dataset_check()

dag_instance = dag_template()
