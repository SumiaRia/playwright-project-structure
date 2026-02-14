from playwright.sync_api import Page
from config.settings import settings


class BasePage:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.settings = settings

    # Navigate method
    def navigate_to(self, url: str):
        self.page.goto(url)
    
    def get_title(self) -> str:
        return self.page.title()
    
    # element interaction methoe "click"
    def click(self, selector: str, timeout: int = None) -> None:
        if timeout is None:
            timeout = settings.TIMEOUT
        self.page.locator(selector).click(timeout=timeout)
    
    def fill(self, selector: str, text: str, timeout: int = None) -> None:
        if timeout is None:
            timeout = settings.TIMEOUT
        self.page.locator(selector).fill(text, timeout=timeout)
    
    def select_option(self, selector:str, value:str) -> None:
        self.selector.select_option(value)
    


