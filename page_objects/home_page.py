from page_objects.base_page import BasePage

class HomePage(BasePage):
    def __init__(self, page, base_url):
        super().__init__(page, base_url)
        self.url = "/"
        self.page = page
        self.base_url = base_url
        
        self.selectors = {
            "heading": "h1",
            "description": ".description",
            "get_started_btn": "a.get-started",
            "navigation": "nav",
            "footer": "footer"
        }
    
    def navigate_to_home(self):
        self.navigate(self.url)
        return self
    
    def get_heading_text(self):
        return self.get_text(self.selectors["heading"])
    
    def is_loaded(self):
        return self.is_visible(self.selectors["heading"])
    
    def click_get_started(self):
        self.click(self.selectors["get_started_btn"])
        self.wait.wait_for_load_state()
        from page_objects.signup_page import SignupPage
        return SignupPage(self.page, self.base_url)
