import os
import time
import logging
from datetime import datetime
from pathlib import Path

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

class Logger:
    @staticmethod
    def info(message):
        logger.info(message)
    
    @staticmethod
    def error(message):
        logger.error(message)
    
    @staticmethod
    def warning(message):
        logger.warning(message)
    
    @staticmethod
    def debug(message):
        logger.debug(message)

class ScreenshotHelper:
    def __init__(self, page, screenshot_dir="reports/screenshots"):
        self.page = page
        self.screenshot_dir = Path(screenshot_dir)
        self.screenshot_dir.mkdir(parents=True, exist_ok=True)
    
    def take_screenshot(self, name):
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{self.screenshot_dir}/{name}_{timestamp}.png"
        self.page.screenshot(path=filename)
        logger.info(f"Screenshot saved: {filename}")
        return filename

class WaitHelper:
    def __init__(self, page, timeout=30000):
        self.page = page
        self.timeout = timeout
    
    def wait_for_selector(self, selector, state="visible", timeout=None):
        timeout = timeout or self.timeout
        self.page.wait_for_selector(selector, state=state, timeout=timeout)
    
    def wait_for_url(self, url, timeout=None):
        timeout = timeout or self.timeout
        self.page.wait_for_url(url, timeout=timeout)
    
    def wait_for_load_state(self, state="networkidle"):
        self.page.wait_for_load_state(state=state)
