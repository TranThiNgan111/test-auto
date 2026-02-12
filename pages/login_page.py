import json
from core.base_page import BasePage
from components.header_component import HeaderComponent
from playwright.sync_api import Page, expect

class LoginPage(BasePage):

    URL = "https://hrm.anhtester.com/erp/login"

    username_input = Page.get_by_label("Your Username")      
    password_input = Page.get_by_label("Your Password")      
    login_button = Page.locator ("//button[contains(@class, 'btn-primary')]")

    def __init__(self, page: Page):
        super().__init__(page)
        self.header = HeaderComponent(page)