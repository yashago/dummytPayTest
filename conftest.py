import pytest
from playwright.sync_api import Page
from pages.DashboardPage import DashboardPage
from pages.LoginPage import LoginPage
from pages.PaymentCardsPage import PaymentCardsPage


@pytest.fixture(scope='function')
def login_page(page: Page) -> LoginPage:
    login = LoginPage(page)
    login.open()
    return login

@pytest.fixture(scope='function')
def login(page: Page):
    login_page = LoginPage(page)
    login_page.open()
    login_page.fillCredentialsAndLogIn()
    return login_page

@pytest.fixture(scope='function')
def payment_cards(login):
    payment_cards_page = fixture_skeleton(PaymentCardsPage, login.page)
    return payment_cards_page

@pytest.fixture(scope='function')
def dashboard(login):
    dashboard_page = fixture_skeleton(DashboardPage, login.page)
    return dashboard_page

def fixture_skeleton(myPage, loginPage):
    newPage = myPage(loginPage)
    newPage.navigateToPage()
    return newPage