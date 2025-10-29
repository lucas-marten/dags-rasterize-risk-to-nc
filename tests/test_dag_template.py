import pytest
from unittest.mock import patch
from airflow.utils.dates import days_ago
from airflow.models import TaskInstance
from dags.dag_template import dag_template

dag = dag_template()

def test_task_ids():
    """Verifica se todas as tasks esperadas existem na DAG."""
    expected_tasks = {"url_check", "log_today", "log_hello_world", "dataset_check"}
    assert expected_tasks.issubset(set(dag.task_dict.keys()))

def test_task_dependencies():
    """Verifica as dependências entre as tasks da DAG."""
    assert dag.get_task("log_today").upstream_task_ids == {"url_check"}
    assert dag.get_task("log_hello_world").upstream_task_ids == {"log_today"}
    assert dag.get_task("dataset_check").upstream_task_ids == {"log_hello_world"}

@patch("scripts.template.func_log_today", return_value="2025-01-01")
@patch("scripts.template.func_log_hello_world", return_value=None)
@patch("ct_dataopstools.checkers.check_url", return_value=True)
@patch("ct_dataopstools.checkers.check_dataset", return_value=True)

def test_task_execution(mock_dataset, mock_url, mock_hello, mock_today):
    """Testa a execução das tasks com mocks para funções externas."""

    # url_check
    url_task = dag.get_task("url_check")
    assert url_task.python_callable() is True
    mock_url.assert_called_once()

    # log_today
    today_task = dag.get_task("log_today")
    assert today_task.python_callable() == "2025-01-01"
    mock_today.assert_called_once()

    # log_hello_world
    hello_task = dag.get_task("log_hello_world")
    hello_task.python_callable()
    mock_hello.assert_called_once()

    # dataset_check
    dataset_task = dag.get_task("dataset_check")
    assert dataset_task.python_callable() is True
    mock_dataset.assert_called_once()
