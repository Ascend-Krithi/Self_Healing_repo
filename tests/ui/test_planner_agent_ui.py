import pytest
from pages.planner_agent_page import PlannerAgentPage
from core.driver_factory import get_driver
from utils.send_email_report import send_report


class TestPlannerAgentUI:
    """UI Test suite for Planner Agent"""

    @pytest.fixture(autouse=True)
    def setup(self):
        """Setup WebDriver"""
        self.driver = get_driver()
        self.planner_page = PlannerAgentPage(self.driver)
        yield
        self.driver.quit()

    def test_tc_002_ui_generate_test_scenarios(self):
        """TS-002 TC-002 UI: Generate test scenarios via multi-agent debate"""
        try:
            # Navigate to Planner Agent page
            self.planner_page.open()
            
            # Enter business requirements
            requirements = "User login functionality with valid and invalid credentials"
            self.planner_page.enter_requirements(requirements)
            
            # Click generate scenarios
            self.planner_page.click_generate_scenarios()
            
            # Validate brainstorming and critique agents are activated
            assert self.planner_page.is_brainstorming_active(), "Brainstorming agent should be active"
            assert self.planner_page.is_critique_active(), "Critique agent should be active"
            
            # Validate scenarios are generated
            scenario_count = self.planner_page.get_scenario_count()
            assert scenario_count > 0, "Scenarios should be generated"
            assert scenario_count <= 15, f"Scenario count should not exceed 15, got {scenario_count}"
            
            # Validate scenario types diversity
            assert self.planner_page.validate_scenario_types(), "Scenario matrix should include diverse types"

        except Exception as e:
            send_report(f"Test TC-002 UI failed: {str(e)}")
            raise

    def test_tc_009_ui_scenario_cap_enforcement(self):
        """TS-009 TC-009 UI: Validate scenario cap enforcement at 15"""
        try:
            # Navigate to Planner Agent page
            self.planner_page.open()
            
            # Enter complex requirements that could generate many scenarios
            requirements = "Complex feature with multiple acceptance criteria: AC1, AC2, AC3, AC4, AC5, AC6, AC7, AC8, AC9, AC10"
            self.planner_page.enter_requirements(requirements)
            
            # Click generate scenarios
            self.planner_page.click_generate_scenarios()
            
            # Validate scenario cap is enforced
            assert self.planner_page.is_scenario_cap_enforced(), "Scenario cap should be enforced at 15"
            
            # Get scenario count
            scenario_count = self.planner_page.get_scenario_count()
            assert scenario_count <= 15, f"Scenario count exceeded cap: {scenario_count}"
            
            # Validate success message
            assert self.planner_page.is_success_message_displayed(), "Success message should be displayed"

        except Exception as e:
            send_report(f"Test TC-009 UI failed: {str(e)}")
            raise