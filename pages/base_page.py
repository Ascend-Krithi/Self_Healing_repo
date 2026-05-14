from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
import yaml


class BasePage:
    """
    Base Page Object class that all page objects inherit from.
    Contains common methods and utilities for all pages.
    """

    def __init__(self, driver):
        """Initialize BasePage with WebDriver instance"""
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        self.base_url = self._load_config()['ui']['base_url']

    def _load_config(self):
        """Load configuration from config.yaml"""
        try:
            with open('config/config.yaml', 'r') as f:
                return yaml.safe_load(f)
        except Exception:
            # Return default config if file not found
            return {'ui': {'base_url': 'http://localhost:8080'}}

    def find_element(self, locator, timeout=10):
        """Find and return a single element"""
        try:
            element = WebDriverWait(self.driver, timeout).until(
                EC.presence_of_element_located(locator)
            )
            return element
        except TimeoutException:
            raise NoSuchElementException(f"Element {locator} not found within {timeout} seconds")

    def find_elements(self, locator, timeout=10):
        """Find and return multiple elements"""
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.presence_of_element_located(locator)
            )
            return self.driver.find_elements(*locator)
        except TimeoutException:
            return []

    def click_element(self, locator, timeout=10):
        """Click on an element"""
        element = self.find_element(locator, timeout)
        WebDriverWait(self.driver, timeout).until(
            EC.element_to_be_clickable(locator)
        )
        element.click()

    def enter_text(self, locator, text, timeout=10):
        """Enter text into an input field"""
        element = self.find_element(locator, timeout)
        element.clear()
        element.send_keys(text)

    def get_text(self, locator, timeout=10):
        """Get text from an element"""
        element = self.find_element(locator, timeout)
        return element.text

    def is_element_visible(self, locator, timeout=10):
        """Check if an element is visible"""
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(locator)
            )
            return True
        except TimeoutException:
            return False

    def is_element_present(self, locator, timeout=10):
        """Check if an element is present in DOM"""
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.presence_of_element_located(locator)
            )
            return True
        except TimeoutException:
            return False

    def wait_for_element_to_disappear(self, locator, timeout=10):
        """Wait for an element to disappear from DOM"""
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.invisibility_of_element_located(locator)
            )
            return True
        except TimeoutException:
            return False

    def get_element_attribute(self, locator, attribute, timeout=10):
        """Get attribute value of an element"""
        element = self.find_element(locator, timeout)
        return element.get_attribute(attribute)

    def scroll_to_element(self, locator, timeout=10):
        """Scroll to an element"""
        element = self.find_element(locator, timeout)
        self.driver.execute_script("arguments[0].scrollIntoView(true);", element)

    def switch_to_frame(self, locator, timeout=10):
        """Switch to an iframe"""
        WebDriverWait(self.driver, timeout).until(
            EC.frame_to_be_available_and_switch_to_it(locator)
        )

    def switch_to_default_content(self):
        """Switch back to default content from iframe"""
        self.driver.switch_to.default_content()

    def get_current_url(self):
        """Get current page URL"""
        return self.driver.current_url

    def get_page_title(self):
        """Get current page title"""
        return self.driver.title

    def refresh_page(self):
        """Refresh the current page"""
        self.driver.refresh()

    def navigate_back(self):
        """Navigate back to previous page"""
        self.driver.back()

    def navigate_forward(self):
        """Navigate forward to next page"""
        self.driver.forward()