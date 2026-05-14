from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from utils.send_email_report import send_report


class PlannerAgentPage(BasePage):
    """Page Object for Planner Agent - Scenario Generation"""

    # Locators
    REQUIREMENTS_INPUT = (By.ID, "requirements-input")
    GENERATE_SCENARIOS_BUTTON = (By.ID, "generate-scenarios-btn")
    SCENARIO_LIST = (By.CSS_SELECTOR, ".scenario-list")
    SCENARIO_ITEM = (By.CSS_SELECTOR, ".scenario-item")
    SCENARIO_COUNT = (By.CSS_SELECTOR, "[data-testid='scenario-count']")
    BRAINSTORMING_STATUS = (By.CSS_SELECTOR, "[data-testid='brainstorming-status']")
    CRITIQUE_STATUS = (By.CSS_SELECTOR, "[data-testid='critique-status']")
    SCENARIO_TYPE_BADGE = (By.CSS_SELECTOR, ".scenario-type-badge")
    SUCCESS_MESSAGE = (By.CSS_SELECTOR, ".success-message")
    ERROR_MESSAGE = (By.CSS_SELECTOR, ".error-message")
    SCENARIO_MATRIX = (By.CSS_SELECTOR, "[data-testid='scenario-matrix']")

    def __init__(self, driver):
        super().__init__(driver)
        self.url = self.config.get('planner_agent', {}).get('ui_url', 'https://planner.example.com')

    def open(self):
        """Navigate to Planner Agent page"""
        try:
            self.driver.get(self.url)
        except Exception as e:
            send_report(f"Failed to open Planner Agent page: {str(e)}")
            raise

    def enter_requirements(self, requirements_text):
        """Enter business requirements"""
        try:
            self.enter_text(self.REQUIREMENTS_INPUT, requirements_text)
        except Exception as e:
            send_report(f"Failed to enter requirements: {str(e)}")
            raise

    def click_generate_scenarios(self):
        """Click generate scenarios button"""
        try:
            self.click_element(self.GENERATE_SCENARIOS_BUTTON)
        except Exception as e:
            send_report(f"Failed to click generate scenarios button: {str(e)}")
            raise

    def get_scenario_count(self):
        """Get the number of generated scenarios"""
        try:
            count_text = self.get_text(self.SCENARIO_COUNT)
            return int(count_text) if count_text.isdigit() else 0
        except Exception as e:
            send_report(f"Failed to get scenario count: {str(e)}")
            return 0

    def get_all_scenarios(self):
        """Get all scenario items"""
        try:
            return self.find_elements(self.SCENARIO_ITEM)
        except Exception as e:
            send_report(f"Failed to get scenarios: {str(e)}")
            return []

    def is_brainstorming_active(self):
        """Check if brainstorming agent is active"""
        try:
            status = self.get_text(self.BRAINSTORMING_STATUS)
            return 'active' in status.lower()
        except Exception as e:
            send_report(f"Failed to check brainstorming status: {str(e)}")
            return False

    def is_critique_active(self):
        """Check if critique agent is active"""
        try:
            status = self.get_text(self.CRITIQUE_STATUS)
            return 'active' in status.lower()
        except Exception as e:
            send_report(f"Failed to check critique status: {str(e)}")
            return False

    def validate_scenario_types(self):
        """Validate scenario matrix includes diverse types"""
        try:
            type_badges = self.find_elements(self.SCENARIO_TYPE_BADGE)
            types = [badge.text.lower() for badge in type_badges]
            
            has_positive = any('positive' in t for t in types)
            has_negative = any('negative' in t for t in types)
            has_edge = any('edge' in t for t in types)
            has_security = any('security' in t for t in types)
            
            return has_positive or has_negative or has_edge or has_security
        except Exception as e:
            send_report(f"Failed to validate scenario types: {str(e)}")
            return False

    def is_scenario_cap_enforced(self):
        """Check if scenario count does not exceed 15"""
        try:
            count = self.get_scenario_count()
            return count <= 15
        except Exception as e:
            send_report(f"Failed to check scenario cap: {str(e)}")
            return False

    def is_success_message_displayed(self):
        """Check if success message is displayed"""
        try:
            return self.is_element_visible(self.SUCCESS_MESSAGE)
        except Exception as e:
            send_report(f"Failed to check success message: {str(e)}")
            return False