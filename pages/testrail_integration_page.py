from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from utils.send_email_report import send_report


class TestRailIntegrationPage(BasePage):
    """Page Object for TestRail Integration"""

    # Locators
    TEST_CASES_INPUT = (By.ID, "test-cases-input")
    PUBLISH_BUTTON = (By.ID, "publish-to-testrail-btn")
    PROJECT_SELECTOR = (By.ID, "project-selector")
    SUITE_SELECTOR = (By.ID, "suite-selector")
    SECTION_SELECTOR = (By.ID, "section-selector")
    AUTHENTICATION_STATUS = (By.CSS_SELECTOR, "[data-testid='auth-status']")
    PUBLISHED_TEST_CASES = (By.CSS_SELECTOR, ".published-test-case")
    TEST_CASE_ID_DISPLAY = (By.CSS_SELECTOR, "[data-testid='testrail-test-case-id']")
    SUCCESS_MESSAGE = (By.CSS_SELECTOR, ".success-message")
    ERROR_MESSAGE = (By.CSS_SELECTOR, ".error-message")
    PUBLICATION_STATUS = (By.CSS_SELECTOR, "[data-testid='publication-status']")

    def __init__(self, driver):
        super().__init__(driver)
        self.url = self.config.get('testrail', {}).get('ui_url', 'https://testrail.example.com')

    def open(self):
        """Navigate to TestRail Integration page"""
        try:
            self.driver.get(self.url)
        except Exception as e:
            send_report(f"Failed to open TestRail Integration page: {str(e)}")
            raise

    def enter_test_cases(self, test_cases_json):
        """Enter JSON-formatted test cases"""
        try:
            self.enter_text(self.TEST_CASES_INPUT, test_cases_json)
        except Exception as e:
            send_report(f"Failed to enter test cases: {str(e)}")
            raise

    def select_project(self, project_name):
        """Select project from dropdown"""
        try:
            self.click_element(self.PROJECT_SELECTOR)
            project_option = (By.XPATH, f"//option[text()='{project_name}']")
            self.click_element(project_option)
        except Exception as e:
            send_report(f"Failed to select project: {str(e)}")
            raise

    def select_suite(self, suite_name):
        """Select suite from dropdown"""
        try:
            self.click_element(self.SUITE_SELECTOR)
            suite_option = (By.XPATH, f"//option[text()='{suite_name}']")
            self.click_element(suite_option)
        except Exception as e:
            send_report(f"Failed to select suite: {str(e)}")
            raise

    def select_section(self, section_name):
        """Select section from dropdown"""
        try:
            self.click_element(self.SECTION_SELECTOR)
            section_option = (By.XPATH, f"//option[text()='{section_name}']")
            self.click_element(section_option)
        except Exception as e:
            send_report(f"Failed to select section: {str(e)}")
            raise

    def click_publish(self):
        """Click publish to TestRail button"""
        try:
            self.click_element(self.PUBLISH_BUTTON)
        except Exception as e:
            send_report(f"Failed to click publish button: {str(e)}")
            raise

    def is_authenticated(self):
        """Check if authentication is successful"""
        try:
            status = self.get_text(self.AUTHENTICATION_STATUS)
            return 'authenticated' in status.lower() or 'success' in status.lower()
        except Exception as e:
            send_report(f"Failed to check authentication status: {str(e)}")
            return False

    def get_published_test_cases(self):
        """Get all published test cases"""
        try:
            return self.find_elements(self.PUBLISHED_TEST_CASES)
        except Exception as e:
            send_report(f"Failed to get published test cases: {str(e)}")
            return []

    def get_test_case_ids(self):
        """Get all TestRail test case IDs"""
        try:
            id_elements = self.find_elements(self.TEST_CASE_ID_DISPLAY)
            return [elem.text for elem in id_elements if elem.text]
        except Exception as e:
            send_report(f"Failed to get test case IDs: {str(e)}")
            return []

    def is_publication_successful(self):
        """Check if publication was successful"""
        try:
            status = self.get_text(self.PUBLICATION_STATUS)
            return 'success' in status.lower() or 'published' in status.lower()
        except Exception as e:
            send_report(f"Failed to check publication status: {str(e)}")
            return False

    def is_success_message_displayed(self):
        """Check if success message is displayed"""
        try:
            return self.is_element_visible(self.SUCCESS_MESSAGE)
        except Exception as e:
            send_report(f"Failed to check success message: {str(e)}")
            return False

    def is_error_message_displayed(self):
        """Check if error message is displayed"""
        try:
            return self.is_element_visible(self.ERROR_MESSAGE)
        except Exception as e:
            send_report(f"Failed to check error message: {str(e)}")
            return False

    def get_error_message_text(self):
        """Get error message text"""
        try:
            return self.get_text(self.ERROR_MESSAGE)
        except Exception as e:
            send_report(f"Failed to get error message text: {str(e)}")
            return None

    def validate_test_cases_created_with_ids(self):
        """Validate test cases are created with unique IDs"""
        try:
            test_case_ids = self.get_test_case_ids()
            if not test_case_ids:
                return False
            
            # Check all IDs are unique
            return len(test_case_ids) == len(set(test_case_ids))
        except Exception as e:
            send_report(f"Failed to validate test case IDs: {str(e)}")
            return False