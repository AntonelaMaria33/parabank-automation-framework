from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class LandingPage(BasePage):
    URL = "https://parabank.parasoft.com/parabank"

    LEFT_MENU_ITEMS = (By.CSS_SELECTOR, "ul.leftmenu li")
    ABOUT_US_LINK = (By.LINK_TEXT, "About Us")
    TRANSFER_FUNDS_LINK = (By.LINK_TEXT, "Transfer Funds")


    def open_landing_page(self):
        self.open(self.URL)

    def get_left_menu_texts(self):
        elements = self.find_all(*self.LEFT_MENU_ITEMS)
        return [element.text.strip() for element in elements if element.text.strip()]

    def click_about_us(self):
        self.click(*self.ABOUT_US_LINK)

    def click_transfer_funds(self):
        self.click(*self.TRANSFER_FUNDS_LINK)
        