from pathlib import Path
import os
import re
import allure
import pytest
from selenium import webdriver


def pytest_addoption(parser):
    parser.addoption('--demo-failure', action='store_true', default=False)


@pytest.fixture(scope='session', autouse=True)
def prepare():
    Path('screenshots').mkdir(exist_ok=True)


@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    if os.getenv('HEADLESS', '1') != '0':
        options.add_argument('--headless=new')
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')
    options.add_argument('--window-size=1440,1000')
    browser = webdriver.Chrome(options=options)
    try:
        browser.get('https://www.saucedemo.com/')
        yield browser
    finally:
        browser.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.failed and report.when in ('setup', 'call'):
        browser = item.funcargs.get('driver')
        if browser:
            try:
                png = browser.get_screenshot_as_png()
                name = re.sub(r'[^a-zA-Z0-9_-]', '_', item.nodeid)
                path = Path('screenshots') / f'{name}_{getattr(item, "execution_count", 1)}.png'
                path.write_bytes(png)
                allure.attach(png, name='Failure screenshot', attachment_type=allure.attachment_type.PNG)
            except Exception as exc:
                allure.attach(str(exc), name='Screenshot error')
