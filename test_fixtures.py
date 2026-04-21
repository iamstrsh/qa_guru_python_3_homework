import pytest
from selene.support.shared import browser


@pytest.fixture()
def setup_duckduck():
    browser.config.base_url = 'https://duckduckgo.com'
    browser.config.window_width = 1280
    browser.config.window_height = 720
    yield
    browser.quit()