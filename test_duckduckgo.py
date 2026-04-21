from selene.support.shared import browser
from selene import be, have

from test_fixtures import setup_duckduck

def test_duckduck(setup_duckduck):
    browser.open('/')
    browser.element('[name="q"]').should(be.blank).type('qa.guru').press_enter()
    browser.element('html').should(have.text('Курсы Тестировщиков'))