import pytest
from playwright.sync_api import sync_playwright
import subprocess
import time

BASE_URL = "http://127.0.0.1:5000"

@pytest.fixture(scope="session", autouse=True)
def start_server():
    proc = subprocess.Popen(["python", "app.py"])
    time.sleep(1)
    yield
    proc.terminate()


def test_clear_cache_button_triggers_all_requests():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto(BASE_URL)

        with page.expect_response("**/clear-cache") as response_info:
            page.click('#clearBtn')
        response = response_info.value
        assert response.status == 200
        json = response.json()
        # 确认返回有 success 字段
        assert "success" in json
        if not json["success"]:
            print("Failed URLs:", json["failed_urls"])
            assert False, f"Some URLs failed: {json['failed_urls']}"

        browser.close()