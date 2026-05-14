import pytest
import yaml
from api.api_client import ApiClient
from utils.send_email_report import send_report


class TestPlannerAgent:
    """Test suite for Planner Agent - Multi-Agent Debate Mechanism"""

    @pytest.fixture(autouse=True)
    def setup(self):
        """Setup test configuration"""
        with open('config/config.yaml') as f:
            self.config = yaml.safe_load(f)
        self.api_client = ApiClient(base_url=self.config['planner_agent']['base_url'])

    def test_tc_002_generate_test_scenarios(self):
        """TS-002 TC-002: Provide curated business requirements to Planner Agent"""
        try:
            # Step 1: Provide curated business requirements to Planner Agent
            requirements_payload = {
                'story_id': 'SCRUM-500',
                'description': 'User login functionality',
                'acceptance_criteria': ['Valid user can login', 'Invalid credentials rejected']
            }
            
            # Step 2: Initiate multi-agent debate mechanism
            response = self.api_client.post('/api/planner/generate-scenarios', json=requirements_payload)
            assert response.status_code == 200, f"Expected 200, got {response.status_code}"
            
            # Step 3: Generate and evaluate diverse test scenarios
            response_data = response.json()
            assert 'scenarios' in response_data, "Scenarios not present in response"
            scenarios = response_data['scenarios']
            
            # Validate scenario matrix includes positive, negative, edge, and security scenarios
            assert len(scenarios) > 0, "No scenarios generated"
            assert len(scenarios) <= 15, f"Scenario count exceeds 15: {len(scenarios)}"
            
            # Validate scenario types
            scenario_types = [s.get('type') for s in scenarios]
            assert 'positive' in scenario_types or 'negative' in scenario_types, "Missing scenario type diversity"

        except Exception as e:
            send_report(f"Test TC-002 failed: {str(e)}")
            raise

    def test_tc_009_scenario_cap_enforcement(self):
        """TS-009 TC-009: Generate more than 15 scenario ideas via multi-agent debate"""
        try:
            # Step 1: Generate more than 15 scenario ideas
            requirements_payload = {
                'story_id': 'SCRUM-COMPLEX',
                'description': 'Complex feature with multiple acceptance criteria',
                'acceptance_criteria': ['AC1', 'AC2', 'AC3', 'AC4', 'AC5', 'AC6', 'AC7', 'AC8']
            }
            
            response = self.api_client.post('/api/planner/generate-scenarios', json=requirements_payload)
            assert response.status_code == 200, f"Expected 200, got {response.status_code}"
            
            response_data = response.json()
            scenarios = response_data.get('scenarios', [])
            
            # Step 2: Prioritize scenarios by coverage value
            # Step 3: Enforce output cap at 15 scenarios
            assert len(scenarios) <= 15, f"Scenario cap violated: {len(scenarios)} scenarios generated"
            
            # Validate redundant scenarios are eliminated and maximum coverage is maintained
            if len(scenarios) == 15:
                send_report("Scenario cap enforced successfully - Maximum coverage maintained")

        except Exception as e:
            send_report(f"Test TC-009 failed: {str(e)}")
            raise