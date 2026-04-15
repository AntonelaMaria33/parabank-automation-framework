from pages.login_page import LoginPage
from pages.home_page import HomePage
from utils.data_reader import load_test_data
from pages.landing_page import LandingPage


def test_valid_login(driver):
    test_data = load_test_data("users.json")
    user = test_data["valid_user"]

    login_page = LoginPage(driver)
    home_page = HomePage(driver)

    login_page.open_login_page()
    login_page.login(user["username"], user["password"])

    assert home_page.get_accounts_overview_title() == "Accounts Overview"


def test_left_menu_links_are_displayed(driver):
    landing_page = LandingPage(driver)

    expected_links = [
            "Solutions",
            "About Us",
            "Services",
            "Products",
            "Locations",
            "Admin Page"
    ]

    landing_page.open_landing_page()
    actual_links = landing_page.get_left_menu_texts()

    assert actual_links == expected_links   

def test_about_us_navigation(driver):
    landing_page = LandingPage(driver)

    landing_page.open_landing_page()
    landing_page.click_about_us()

    assert "About Us" in driver.page_source 

def test_access_restricted_without_login(driver):
    landing_page = LandingPage(driver)

    landing_page.open_landing_page()
    landing_page.click_transfer_funds()

    assert "xml-viewer-style" in driver.page_source

def test_accounts_are_displayed(driver):
    test_data = load_test_data("users.json")
    user = test_data["valid_user"]

    login_page = LoginPage(driver)
    home_page = HomePage(driver)

    login_page.open_login_page()
    login_page.login(user["username"], user["password"])

    accounts_count = home_page.get_accounts_count()

    assert accounts_count > 0   

def test_account_details_are_accessible(driver):
    test_data = load_test_data("users.json")
    user = test_data["valid_user"]

    login_page = LoginPage(driver)
    home_page = HomePage(driver)

    login_page.open_login_page()
    login_page.login(user["username"], user["password"])

    home_page.click_first_account()

    assert home_page.get_account_details_title() == "Account Details"     