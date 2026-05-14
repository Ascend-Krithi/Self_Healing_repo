import pytest
import json
from pages.authoring_agent_page import AuthoringAgentPage
from core.driver_factory import get_driver
from utils.send_email_report import send_report


class TestAuthoringAgentUI:
    """UI Test suite for Authoring Agent"""

    @pytest.fixture(autouse=True)
    def setup(self):
        """Setup WebDriver"""
        self.driver = get_driver()
        self.authoring_page = AuthoringAgentPage(self.driver)
        yield
        self.driver.quit()

    def test_tc_003_ui_generate_test_cases(self):
        """TS-003 TC-003 UI: Generate test cases from approved scenarios"""
        try:
            # Navigate to Authoring Agent page
            self.authoring_page.open()
            
            # Prepare scenarios JSON
            scenarios = json.dumps({
                'scenarios': [
                    {'scenario_id': 'TS-001', 'description': 'Valid user login', 'type': 'positive'},
                    {'scenario_id': 'TS-002', 'description': 'Invalid credentials', 'type': 'negative'}
                ]
            })
            
            # Enter scenarios
            self.authoring_page.enter_scenarios(scenarios)
            
            # Click generate test cases
            self.authoring_page.click_generate_test_cases()
            
            # Validate test cases are generated
            test_cases = self.authoring_page.get_all_test_cases()
            assert len(test_cases) > 0, "Test cases should be generated"
            
            # Validate test case structure
            assert self.authoring_page.validate_test_case_structure(), "Test cases should contain all required metadata"
            
            # Validate JSON output is valid
            assert self.authoring_page.is_json_valid(), "JSON output should be valid"
            
            # Validate success message
            assert self.authoring_page.is_success_message_displayed(), "Success message should be displayed"

        except Exception as e:
            send_report(f"Test TC-003 UI failed: {str(e)}")
            raise