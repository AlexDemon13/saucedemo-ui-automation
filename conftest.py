import os
from selenium.webdriver.remote.client_config import ClientConfig
from selenium.webdriver.remote.remote_connection import RemoteConnection

import allure
import pytest
from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from utils.attachments import (
    attach_screenshot,
    attach_html,
    attach_browser_logs,
    attach_video
)

load_dotenv()


@pytest.fixture(scope="session")
def base_url():
    return os.getenv(
        "BASE_URL",
        "https://www.saucedemo.com/"
    )


@pytest.fixture(scope="function")
def driver(request):
    options = Options()

    options.add_argument("--window-size=1920,1080")

    options.set_capability(
        "goog:loggingPrefs",
        {"browser": "ALL"}
    )

    remote = os.getenv("REMOTE", "false").lower() == "true"
    enable_video = os.getenv(
        "ENABLE_VIDEO", "true"
    ).lower() == "true"

    if remote:
        selenoid_url = os.environ["SELENOID_URL"]
        username = os.environ["SELENOID_USER"]
        password = os.environ["SELENOID_PASSWORD"]

        options.browser_version = os.getenv(
            "BROWSER_VERSION", "160.0"
        )

        options.set_capability(
            "selenoid:options",
            {
                "enableVNC": os.getenv(
                    "ENABLE_VNC", "true"
                ).lower() == "true",
                "enableVideo": enable_video,
                "screenResolution": "1920x1080x24",
                "sessionTimeout": "5m",
                "name": request.node.name
            }
        )

        client_config = ClientConfig(
            remote_server_addr=selenoid_url,
            username=username,
            password=password
        )

        connection = RemoteConnection(
            client_config=client_config
        )

        connection.add_command(
            "getLog",
            "POST",
            "/session/$sessionId/se/log"
        )

        browser = webdriver.Remote(
            command_executor=connection,
            options=options
        )

    else:
        if os.getenv("HEADLESS", "false").lower() == "true":
            options.add_argument("--headless=new")

        browser = webdriver.Chrome(options=options)

    session_id = browser.session_id

    yield browser

    try:
        for attachment in (
            attach_screenshot,
            attach_html,
            attach_browser_logs
        ):
            try:
                attachment(browser)
            except Exception as error:
                allure.attach(
                    str(error),
                    name=f"{attachment.__name__} error",
                    attachment_type=allure.attachment_type.TEXT
                )
    finally:
        browser.quit()

    if remote and enable_video:
        attach_video(
            selenoid_url,
            session_id,
            username,
            password
        )


@pytest.fixture
def authorized_user(driver, base_url):
    login_page = LoginPage(driver)
    login_page.open_login_page(base_url)

    login_page.login(
        os.getenv("STANDARD_USER"),
        os.getenv("PASSWORD")
    )

    return InventoryPage(driver)