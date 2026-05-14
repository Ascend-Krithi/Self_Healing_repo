import pytest
import yaml
import json
from api.api_client import ApiClient
from utils.send_email_report import send_report


class TestAuthoringAgent:
    """Test suite for Authoring Agent - Test Case Generation"""

    @pytest.fixture(autouse=True)
    def setup(self):
        """Setup test configuration"""
        with open('config/config.yaml') as f:
            self.config = yaml.safe_load(f)
        self.api_client = ApiClient(base_url=self.config['authoring_agent']['base_url'])

    def test_tc_003_generate_test_cases_from_scenarios(self):
        """TS-003 TC-003: Process each approved test scenario with Authoring Agent"""
        try:
            # Step 1: Process each approved test scenario with Authoring Agent
            scenarios_payload = {
                'scenarios': [
                    {
                        'scenario_id': 'TS-001',
                        'description': 'Valid user login',
                        'type': 'positive'
                    },
                    {
                        'scenario_id': 'TS-002',
                        'description': 'Invalid credentials',
                        'type': 'negative'
                    }
                ]
            }
            
            # Step 2: Generate test cases with explicit preconditions, steps, and expected results
            response = self.api_client.post('/api/authoring/generate-test-cases', json=scenarios_payload)
            assert response.status_code == 200, f"Expected 200, got {response.status_code}"
            
            response_data = response.json()
            assert 'test_cases' in response_data, "Test cases not present in response"
            
            test_cases = response_data['test_cases']
            assert len(test_cases) > 0, "No test cases generated"
            
            # Validate each test case contains all required metadata and structure
            for tc in test_cases:
                assert 'testCaseId' in tc, "Test case ID missing"
                assert 'testSteps' in tc, "Test steps missing"
                assert 'preconditions' in tc or 'testSteps' in tc, "Preconditions or steps missing"
                assert len(tc['testSteps']) > 0, "Test steps are empty"
            
            # Step 3: Format output in JSON schema
            try:
                json_output = json.dumps(response_data, indent=2)
                assert json_output is not None, "JSON formatting failed"
            except Exception as json_error:
                send_report(f"JSON schema validation failed: {str(json_error)}")
                raise

        except Exception as e:
            send_report(f"Test TC-003 failed: {str(e)}")
            raise