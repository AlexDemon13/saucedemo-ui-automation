import json
from time import sleep
from urllib.parse import urlsplit

import allure
import requests


def attach_screenshot(driver):
    allure.attach(
        driver.get_screenshot_as_png(),
        name="Screenshot",
        attachment_type=allure.attachment_type.PNG
    )


def attach_html(driver):
    allure.attach(
        driver.page_source,
        name="Page source",
        attachment_type=allure.attachment_type.HTML
    )


def attach_browser_logs(driver):
    if hasattr(driver, "get_log"):
        logs = driver.get_log("browser")
    else:
        logs = driver.execute(
            "getLog",
            {"type": "browser"}
        )["value"]

    allure.attach(
        json.dumps(
            logs,
            indent=4,
            ensure_ascii=False
        ),
        name="Browser logs",
        attachment_type=allure.attachment_type.JSON
    )


def attach_video(selenoid_url, session_id, username, password):
    endpoint = urlsplit(selenoid_url)

    video_url = (
        f"{endpoint.scheme}://{endpoint.netloc}"
        f"/video/{session_id}.mp4"
    )

    for _ in range(10):
        try:
            response = requests.get(
                video_url,
                auth=(username, password),
                timeout=10
            )

            if response.status_code == 200 and response.content:
                allure.attach(
                    response.content,
                    name="Video",
                    attachment_type=allure.attachment_type.MP4
                )
                return

            if response.status_code != 404:
                break

        except requests.RequestException:
            pass

        sleep(2)

    allure.attach(
        "Не удалось получить видео из Selenoid",
        name="Video download error",
        attachment_type=allure.attachment_type.TEXT
    )