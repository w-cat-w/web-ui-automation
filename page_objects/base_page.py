from abc import ABC
from utils.helpers import WaitHelper, ScreenshotHelper

class BasePage(ABC):
    def __init__(self, page, base_url):
        self.page = page
        self.base_url = base_url
        self.wait = WaitHelper(page)
        self.screenshot = ScreenshotHelper(page)
    
    def navigate(self, path=""):
        url = f"{self.base_url}{path}"
        self.page.goto(url)
        self.wait.wait_for_load_state()
        return self
    
    def get_title(self):
        return self.page.title()
    
    def find_element(self, selector):
        return self.page.locator(selector)
    
    def click(self, selector):
        self.find_element(selector).click()
    
    def fill(self, selector, text):
        self.find_element(selector).fill(text)
    
    def get_text(self, selector):
        return self.find_element(selector).text_content()
    
    def is_visible(self, selector):
        return self.find_element(selector).is_visible()
