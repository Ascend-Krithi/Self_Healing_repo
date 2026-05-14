from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from utils.send_email_report import send_report


class JiraRequirementsPage(BasePage):
    """Page Object for Jira Requirements Management"""

    # Locators
    STORY_ID_INPUT = (By.ID, "story-id-input")
    FETCH_BUTTON = (By.ID, "fetch-requirements-btn")
    DESCRIPTION_FIELD = (By.CSS_SELECTOR, "[data-testid='description-field']")
    ACCEPTANCE_CRITERIA_FIELD = (By.CSS_SELECTOR, "[data-testid='acceptance-criteria-field']")
    VALIDATION_MESSAGE = (By.CSS_SELECTOR, ".validation-message")
    ERROR_MESSAGE = (By.CSS_SELECTOR, ".error-message")
    SUCCESS_MESSAGE = (By.CSS_SELECTOR, ".success-message")
    STORY_TITLE = (By.CSS_SELECTOR, "h1.story-title")
    ATTACHMENTS_SECTION = (By.CSS_SELECTOR, "[data-testid='attachments-section']")

    def __init__(self, driver):
        super().__init__(driver)
        self.url = self.config.get('jira', {}).get('ui_url', 'https://jira.example.com')

    def open(self):
        """Navigate to Jira Requirements page"""
        try:
            self.driver.get(self.url)
        except Exception as e:
            send_report(f"Failed to open Jira Requirements page: {str(e)}")
            raise

    def enter_story_id(self, story_id):
        """Enter story ID in the input field"""
        try:
            self.enter_text(self.STORY_ID_INPUT, story_id)
        except Exception as e:
            send_report(f"Failed to enter story ID: {str(e)}")
            raise

    def click_fetch_requirements(self):
        """Click the fetch requirements button"""
        try:
            self.click_element(self.FETCH_BUTTON)
        except Exception as e:
            send_report(f"Failed to click fetch requirements button: {str(e)}")
            raise

    def get_description(self):
        """Get the story description text"""
        try:
            return self.get_text(self.DESCRIPTION_FIELD)
        except Exception as e:
            send_report(f"Failed to get description: {str(e)}")
            raise

    def get_acceptance_criteria(self):
        """Get the acceptance criteria text"""
        try:
            return self.get_text(self.ACCEPTANCE_CRITERIA_FIELD)
        except Exception as e:
            send_report(f"Failed to get acceptance criteria: {str(e)}")
            raise

    def is_validation_message_displayed(self):
        """Check if validation message is displayed"""
        try:
            return self.is_element_visible(self.VALIDATION_MESSAGE)
        except Exception as e:
            send_report(f"Failed to check validation message: {str(e)}")
            return False

    def is_error_message_displayed(self):
        """Check if error message is displayed"""
        try:
            return self.is_element_visible(self.ERROR_MESSAGE)
        except Exception as e:
            send_report(f"Failed to check error message: {str(e)}")
            return False

    def is_success_message_displayed(self):
        """Check if success message is displayed"""
        try:
            return self.is_element_visible(self.SUCCESS_MESSAGE)
        except Exception as e:
            send_report(f"Failed to check success message: {str(e)}")
            return False

    def get_error_message_text(self):
        """Get the error message text"""
        try:
            return self.get_text(self.ERROR_MESSAGE)
        except Exception as e:
            send_report(f"Failed to get error message text: {str(e)}")
            raise

    def is_story_loaded(self):
        """Check if story is loaded successfully"""
        try:
            return self.is_element_visible(self.STORY_TITLE)
        except Exception as e:
            send_report(f"Failed to check if story is loaded: {str(e)}")
            return False

    def has_attachments(self):
        """Check if story has attachments"""
        try:
            return self.is_element_visible(self.ATTACHMENTS_SECTION)
        except Exception as e:
            send_report(f"Failed to check attachments: {str(e)}")
            return False

    def validate_required_fields(self):
        """Validate all required fields are present"""
        try:
            description = self.get_description()
            acceptance_criteria = self.get_acceptance_criteria()
            
            return bool(description and acceptance_criteria)
        except Exception as e:
            send_report(f"Failed to validate required fields: {str(e)}")
            return False