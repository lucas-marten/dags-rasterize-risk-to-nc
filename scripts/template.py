from datetime import datetime
import logging

log = logging.getLogger(__name__)

def func_log_today():
    """
    Logs and returns today's date in the format YYYY-MM-DD.

    Returns:
        str: Today's date as a string.
    """
    today = datetime.today().strftime('%Y-%m-%d')
    log.info(f"Hoje é {today}")
    return today

def func_log_hello_world():
    """
    Logs a simple 'hello world' message.
    """
    log.info("hello world")
