import pytest
from pages.jira_requirements_page import JiraRequirementsPage
from core.driver_factory import get_driver
from utils.send_email_report import send_report


class TestRequirementsAgentUI:
    """UI Test suite for Requirements Agent"""

    @pytest.fixture(autouse=True)
    def setup(self):
        """Setup WebDriver"""
        self.driver = get_driver()
        self.jira_page = JiraRequirementsPage(self.driver)
        yield
        self.driver.quit()

    def test_tc_001_ui_fetch_jira_story(self):
        """TS-001 TC-001 UI: Fetch Jira story with valid credentials"""
        try:
            # Navigate to Jira Requirements page
            self.jira_page.open()
            
            # Enter story ID
            self.jira_page.enter_story_id("SCRUM-500")
            
            # Click fetch requirements
            self.jira_page.click_fetch_requirements()
            
            # Validate story is loaded
            assert self.jira_page.is_story_loaded(), "Story should be loaded"
            
            # Validate required fields are present
            assert self.jira_page.validate_required_fields(), "All required fields should be present"
            
            # Validate description is not empty
            description = self.jira_page.get_description()
            assert description, "Description should not be empty"
            
            # Validate acceptance criteria is present
            acceptance_criteria = self.jira_page.get_acceptance_criteria()
            assert acceptance_criteria, "Acceptance criteria should be present"

        except Exception as e:
            send_report(f"Test TC-001 UI failed: {str(e)}")
            raise

    def test_tc_010_ui_empty_description_validation(self):
        """TS-010 TC-010 UI: Validate empty description field handling"""
        try:
            # Navigate to Jira Requirements page
            self.jira_page.open()
            
            # Enter story ID with empty description
            self.jira_page.enter_story_id("SCRUM-EMPTY-DESC")
            
            # Click fetch requirements
            self.jira_page.click_fetch_requirements()
            
            # Validate error message is displayed
            assert self.jira_page.is_error_message_displayed(), "Error message should be displayed"
            
            # Validate error message content
            error_message = self.jira_page.get_error_message_text()
            assert 'empty' in error_message.lower() or 'missing' in error_message.lower(), "Error should mention empty/missing description"

        except Exception as e:
            send_report(f"Test TC-010 UI failed: {str(e)}")
            raise

    def test_tc_013_ui_minimal_description_length(self):
        """TS-013 TC-013 UI: Validate minimal description length handling"""
        try:
            # Navigate to Jira Requirements page
            self.jira_page.open()
            
            # Enter story ID with minimal description
            self.jira_page.enter_story_id("SCRUM-MIN-DESC")
            
            # Click fetch requirements
            self.jira_page.click_fetch_requirements()
            
            # Validate validation message is displayed
            assert self.jira_page.is_validation_message_displayed(), "Validation message should be displayed"
            
            # Get description
            description = self.jira_page.get_description()
            
            # Validate description is flagged as insufficient
            if description and len(description.strip()) <= 1:
                assert self.jira_page.is_error_message_displayed(), "Error should be displayed for insufficient description"

        except Exception as e:
            send_report(f"Test TC-013 UI failed: {str(e)}")
            raise