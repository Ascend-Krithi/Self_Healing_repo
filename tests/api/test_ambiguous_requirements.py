import pytest
import yaml
from api.api_client import ApiClient
from utils.send_email_report import send_report


class TestAmbiguousRequirements:
    """Test suite for Ambiguous Requirements Handling"""

    @pytest.fixture(autouse=True)
    def setup(self):
        """Setup test configuration"""
        with open('config/config.yaml') as f:
            self.config = yaml.safe_load(f)
        self.api_client = ApiClient(base_url=self.config['requirements_agent']['base_url'])

    def test_tc_005_missing_acceptance_criteria(self):
        """TS-005 TC-005: Analyze user story with missing acceptance criteria"""
        try:
            # Step 1: Analyze user story with missing acceptance criteria
            story_payload = {
                'story_id': 'SCRUM-NO-AC',
                'description': 'User story description',
                'acceptance_criteria': None
            }
            
            response = self.api_client.post('/api/requirements/validate', json=story_payload)
            
            # Step 2: System detects ambiguity
            if response.status_code == 200:
                response_data = response.json()
                
                if response_data.get('ambiguity_detected') or not story_payload['acceptance_criteria']:
                    # Step 3: Flag requirement and escalate to product owner
                    error_message = "Ambiguity detected: Missing acceptance criteria - Escalation logged and product owner notified"
                    send_report(error_message)
                    
                    # Step 4: Pause pipeline until QE sign-off is provided
                    assert response_data.get('pipeline_paused', False), "Pipeline should be paused"
                    assert response_data.get('test_cases_published', True) == False, "No test cases should be published without approval"

        except Exception as e:
            send_report(f"Test TC-005 failed: {str(e)}")
            raise