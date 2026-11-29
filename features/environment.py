import socket
import subprocess
import sys
import time
from pathlib import Path

from selenium import webdriver


HOST = "127.0.0.1"
PORT = 8080


def _stop_app(context):
    process = getattr(context, "app_process", None)
    if process is not None and process.poll() is None:
        process.terminate()
        try:
            process.wait(timeout=5)
        except subprocess.TimeoutExpired:
            process.kill()
            process.wait()


def before_all(context):
    app_path = Path(__file__).resolve().parents[1] / "login_app.py"
    context.app_process = subprocess.Popen(
        [sys.executable, str(app_path), "--host", HOST, "--port", str(PORT)],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )

    deadline = time.monotonic() + 10
    while time.monotonic() < deadline:
        if context.app_process.poll() is not None:
            raise RuntimeError(
                f"Login demo server exited with status {context.app_process.returncode}; "
                f"port {PORT} may already be in use."
            )
        try:
            with socket.create_connection((HOST, PORT), timeout=0.2):
                break
        except OSError:
            time.sleep(0.1)
    else:
        _stop_app(context)
        raise RuntimeError(f"Login demo server did not start on {HOST}:{PORT}.")

    try:
        context.driver = webdriver.Chrome()
        context.driver.implicitly_wait(10)
    except Exception:
        _stop_app(context)
        raise


def after_scenario(context, scenario):
    if scenario.status == "failed":
        driver = getattr(context, "driver", None)
        if driver is not None:
            driver.save_screenshot(f"failed_{scenario.name}.png")


def after_all(context):
    driver = getattr(context, "driver", None)
    try:
        if driver is not None:
            driver.quit()
    finally:
        _stop_app(context)
