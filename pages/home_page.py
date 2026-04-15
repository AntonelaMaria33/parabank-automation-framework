from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class HomePage(BasePage):
    ACCOUNTS_OVERVIEW_TITLE = (By.CSS_SELECTOR, "div#showOverview h1.title")
    ACCOUNTS_ROWS = (By.CSS_SELECTOR, "#accountTable tbody tr")
    FIRST_ACCOUNT_LINK = (By.CSS_SELECTOR, "#accountTable tbody tr:first-child td a")
    ACCOUNT_DETAILS_TITLE = (By.CSS_SELECTOR, "h1.title")

    def get_accounts_overview_title(self):
        return self.get_text(*self.ACCOUNTS_OVERVIEW_TITLE)

    def get_accounts_count(self):
        return len(self.find_all(*self.ACCOUNTS_ROWS))
    
    def click_first_account(self):
        self.click(*self.FIRST_ACCOUNT_LINK)

    def get_account_details_title(self):
        return self.get_text(*self.ACCOUNT_DETAILS_TITLE)