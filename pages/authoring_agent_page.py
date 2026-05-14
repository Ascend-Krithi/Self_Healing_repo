from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from utils.send_email_report import send_report


class AuthoringAgentPage(BasePage):
    """Page Object for Authoring Agent - Test Case Generation"""

    # Locators
    SCENARIOS_INPUT = (By.ID, "scenarios-input")
    GENERATE_TEST_CASES_BUTTON = (By.ID, "generate-test-cases-btn")
    TEST_CASE_LIST = (By.CSS_SELECTOR, ".test-case-list")
    TEST_CASE_ITEM = (By.CSS_SELECTOR, ".test-case-item")
    TEST_CASE_ID = (By.CSS_SELECTOR, "[data-testid='test-case-id']")
    PRECONDITIONS_FIELD = (By.CSS_SELECTOR, "[data-testid='preconditions']")
    TEST_STEPS_FIELD = (By.CSS_SELECTOR, "[data-testid='test-steps']")
    EXPECTED_RESULTS_FIELD = (By.CSS_SELECTOR, "[data-testid='expected-results']")
    JSON_OUTPUT = (By.CSS_SELECTOR, "[data-testid='json-output']")
    VALIDATION_STATUS = (By.CSS_SELECTOR, "[data-testid='validation-status']")
    SUCCESS_MESSAGE = (By.CSS_SELECTOR, ".success-message")
    ERROR_MESSAGE = (By.CSS_SELECTOR, ".error-message")

    def __init__(self, driver):
        super().__init__(driver)
        self.url = self.config.get('authoring_agent', {}).get('ui_url', 'https://authoring.example.com')

    def open(self):
        """Navigate to Authoring Agent page"""
        try:
            self.driver.get(self.url)
        except Exception as e:
            send_report(f"Failed to open Authoring Agent page: {str(e)}")
            raise

    def enter_scenarios(self, scenarios_json):
        """Enter approved scenarios"""
        try:
            self.enter_text(self.SCENARIOS_INPUT, scenarios_json)
        except Exception as e:
            send_report(f"Failed to enter scenarios: {str(e)}")
            raise

    def click_generate_test_cases(self):
        """Click generate test cases button"""
        try:
            self.click_element(self.GENERATE_TEST_CASES_BUTTON)
        except Exception as e:
            send_report(f"Failed to click generate test cases button: {str(e)}")
            raise

    def get_all_test_cases(self):
        """Get all generated test case items"""
        try:
            return self.find_elements(self.TEST_CASE_ITEM)
        except Exception as e:
            send_report(f"Failed to get test cases: {str(e)}")
            return []

    def get_test_case_id(self, index=0):
        """Get test case ID by index"""
        try:
            test_case_ids = self.find_elements(self.TEST_CASE_ID)
            if test_case_ids and len(test_case_ids) > index:
                return test_case_ids[index].text
            return None
        except Exception as e:
            send_report(f"Failed to get test case ID: {str(e)}")
            return None

    def get_preconditions(self, index=0):
        """Get preconditions for a test case"""
        try:
            preconditions = self.find_elements(self.PRECONDITIONS_FIELD)
            if preconditions and len(preconditions) > index:
                return preconditions[index].text
            return None
        except Exception as e:
            send_report(f"Failed to get preconditions: {str(e)}")
            return None

    def get_test_steps(self, index=0):
        """Get test steps for a test case"""
        try:
            test_steps = self.find_elements(self.TEST_STEPS_FIELD)
            if test_steps and len(test_steps) > index:
                return test_steps[index].text
            return None
        except Exception as e:
            send_report(f"Failed to get test steps: {str(e)}")
            return None

    def get_expected_results(self, index=0):
        """Get expected results for a test case"""
        try:
            expected_results = self.find_elements(self.EXPECTED_RESULTS_FIELD)
            if expected_results and len(expected_results) > index:
                return expected_results[index].text
            return None
        except Exception as e:
            send_report(f"Failed to get expected results: {str(e)}")
            return None

    def get_json_output(self):
        """Get JSON formatted output"""
        try:
            return self.get_text(self.JSON_OUTPUT)
        except Exception as e:
            send_report(f"Failed to get JSON output: {str(e)}")
            return None

    def is_json_valid(self):
        """Check if JSON output is valid"""
        try:
            import json
            json_text = self.get_json_output()
            if json_text:
                json.loads(json_text)
                return True
            return False
        except Exception as e:
            send_report(f"JSON validation failed: {str(e)}")
            return False

    def validate_test_case_structure(self):
        """Validate test case contains all required metadata"""
        try:
            test_cases = self.get_all_test_cases()
            if not test_cases:
                return False
            
            for i in range(len(test_cases)):
                test_case_id = self.get_test_case_id(i)
                test_steps = self.get_test_steps(i)
                
                if not test_case_id or not test_steps:
                    return False
            
            return True
        except Exception as e:
            send_report(f"Failed to validate test case structure: {str(e)}")
            return False

    def is_success_message_displayed(self):
        """Check if success message is displayed"""
        try:
            return self.is_element_visible(self.SUCCESS_MESSAGE)
        except Exception as e:
            send_report(f"Failed to check success message: {str(e)}")
            return False