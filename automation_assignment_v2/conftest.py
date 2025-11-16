import os, pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.options import Options

HEADLESS_ENV = os.getenv('HEADLESS', '').lower()
# Default to headless unless explicitly set to 'false'
HEADLESS = True if HEADLESS_ENV == '' else (HEADLESS_ENV != 'false')

@pytest.fixture(scope='session')
def base_url():
    return 'https://practice.automationtesting.in/'

@pytest.fixture(scope='session')
def browser():
    options = Options()
    if HEADLESS:
        # New headless mode flag recommended for modern Chrome
        options.add_argument('--headless=new')
        options.add_argument('--no-sandbox')
        options.add_argument('--disable-dev-shm-usage')
        options.add_argument('--disable-gpu')
    options.add_argument('--window-size=1600,1000')
    # Optional: run chrome in incognito to avoid cached sessions
    options.add_argument('--incognito')
    driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()), options=options)
    driver.implicitly_wait(5)
    yield driver
    driver.quit()
