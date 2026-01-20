import pytest
from page_objects.home_page import HomePage

class TestHomePage:
    @pytest.fixture(autouse=True)
    def setup(self, page, base_url):
        self.home_page = HomePage(page, base_url)
    
    def test_home_page_title(self, page, base_url):
        page.goto(base_url)
        assert "Example Domain" in page.title()
    
    def test_home_page_loaded(self):
        self.home_page.navigate_to_home()
        assert self.home_page.is_loaded()
    
    def test_home_page_heading(self):
        self.home_page.navigate_to_home()
        heading = self.home_page.get_heading_text()
        assert heading == "Example Domain"
    
    def test_home_page_navigation_exists(self):
        self.home_page.navigate_to_home()
        assert self.home_page.is_visible("nav")
    
    def test_home_page_footer_exists(self):
        self.home_page.navigate_to_home()
        assert self.home_page.is_visible("footer")

if __name__ == "__main__":
    pytest.main([__file__, "-v"])
