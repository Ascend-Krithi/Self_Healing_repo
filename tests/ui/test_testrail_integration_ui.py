import pytest
import json
from pages.testrail_integration_page import TestRailIntegrationPage
from core.driver_factory import get_driver
from utils.send_email_report import send_report


class TestTestRailIntegrationUI:
    """UI Test suite for TestRail Integration"""

    @pytest.fixture(autouse=True)
    def setup(self):
        """Setup WebDriver"""
        self.driver = get_driver()
        self.testrail_page = TestRailIntegrationPage(self.driver)
        yield
        self.driver.quit()

    def test_tc_004_ui_publish_test_cases_to_testrail(self):
        """TS-004 TC-004 UI: Publish test cases to TestRail"""
        try:
            # Navigate to TestRail Integration page
            self.testrail_page.open()
            
            # Prepare test cases JSON
            test_cases = json.dumps({
                'test_cases': [
                    {
                        'title': 'Valid user login test',
                        'custom_steps': [
                            {'content': 'Navigate to login page', 'expected': 'Login page displayed'},
                            {'content': 'Enter valid credentials', 'expected': 'User logged in successfully'}
                        ]
                    }
                ]
            })
            
            # Enter test cases
            self.testrail_page.enter_test_cases(test_cases)
            
            # Select project, suite, and section
            self.testrail_page.select_project("Test Automation Project")
            self.testrail_page.select_suite("Regression Suite")
            self.testrail_page.select_section("Login Tests")
            
            # Validate authentication
            assert self.testrail_page.is_authenticated(), "Authentication should be successful"
            
            # Click publish
            self.testrail_page.click_publish()
            
            # Validate publication is successful
            assert self.testrail_page.is_publication_successful(), "Publication should be successful"
            
            # Validate test cases are created with unique IDs
            assert self.testrail_page.validate_test_cases_created_with_ids(), "Test cases should have unique IDs"
            
            # Validate success message
            assert self.testrail_page.is_success_message_displayed(), "Success message should be displayed"

        except Exception as e:
            send_report(f"Test TC-004 UI failed: {str(e)}")
            raise

    def test_tc_014_ui_invalid_testrail_credentials(self):
        """TS-014 TC-014 UI: Attempt authentication with invalid credentials"""
        try:
            # Navigate to TestRail Integration page
            self.testrail_page.open()
            
            # Prepare test cases JSON
            test_cases = json.dumps({'test_cases': [{'title': 'Test case'}]})
            
            # Enter test cases
            self.testrail_page.enter_test_cases(test_cases)
            
            # Validate authentication fails
            assert not self.testrail_page.is_authenticated(), "Authentication should fail with invalid credentials"
            
            # Click publish (should fail)
            self.testrail_page.click_publish()
            
            # Validate error message is displayed
            assert self.testrail_page.is_error_message_displayed(), "Error message should be displayed"
            
            # Validate error message content
            error_message = self.testrail_page.get_error_message_text()
            assert 'authentication' in error_message.lower() or 'credentials' in error_message.lower(), "Error should mention authentication/credentials"
            
            # Validate no test cases are published
            published_cases = self.testrail_page.get_published_test_cases()
            assert len(published_cases) == 0, "No test cases should be published with invalid credentials"

        except Exception as e:
            send_report(f"Test TC-014 UI failed: {str(e)}")
            raise