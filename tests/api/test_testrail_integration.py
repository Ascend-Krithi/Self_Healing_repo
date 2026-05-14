import pytest
import yaml
from api.api_client import ApiClient
from utils.send_email_report import send_report


class TestTestRailIntegration:
    """Test suite for TestRail Integration - Test Case Publication"""

    @pytest.fixture(autouse=True)
    def setup(self):
        """Setup test configuration"""
        with open('config/config.yaml') as f:
            self.config = yaml.safe_load(f)
        self.api_client = ApiClient(base_url=self.config['testrail']['base_url'])

    def test_tc_004_publish_test_cases_to_testrail(self):
        """TS-004 TC-004: Prepare JSON-formatted test cases and publish to TestRail"""
        try:
            # Step 1: Prepare JSON-formatted test cases
            test_cases_payload = {
                'test_cases': [
                    {
                        'title': 'Valid user login test',
                        'section_id': 65,
                        'custom_steps': [
                            {'content': 'Navigate to login page', 'expected': 'Login page displayed'},
                            {'content': 'Enter valid credentials', 'expected': 'User logged in successfully'}
                        ]
                    }
                ]
            }
            
            # Step 2: Authenticate with TestRail API using valid credentials
            headers = {
                'Authorization': f"Basic {self.config['testrail']['api_key']}",
                'Content-Type': 'application/json'
            }
            self.api_client.headers = headers
            
            # Step 3: POST test cases to designated project suite
            response = self.api_client.post(
                f"/index.php?/api/v2/add_cases/{self.config['testrail']['section_id']}",
                json=test_cases_payload
            )
            
            assert response.status_code in [200, 201], f"Expected 200/201, got {response.status_code}"
            
            # Validate test cases are created with unique IDs in TestRail
            response_data = response.json()
            if isinstance(response_data, list):
                for tc in response_data:
                    assert 'id' in tc, "Test case ID not assigned"
            elif isinstance(response_data, dict) and 'id' in response_data:
                assert response_data['id'] is not None, "Test case ID is null"

        except Exception as e:
            send_report(f"Test TC-004 failed: {str(e)}")
            raise

    def test_tc_014_invalid_testrail_credentials(self):
        """TS-014 TC-014: Attempt to authenticate with TestRail API using invalid credentials"""
        try:
            # Step 1: Attempt to authenticate with TestRail API using invalid credentials
            headers = {
                'Authorization': 'Basic invalid_credentials_12345',
                'Content-Type': 'application/json'
            }
            self.api_client.headers = headers
            
            test_cases_payload = {'test_cases': [{'title': 'Test case'}]}
            
            # Step 2: System receives unauthorized access response
            response = self.api_client.post(
                f"/index.php?/api/v2/add_cases/65",
                json=test_cases_payload
            )
            
            assert response.status_code in [401, 403], f"Expected 401/403, got {response.status_code}"
            
            # Step 3: Log authentication failure with security alert
            error_message = f"Authentication failed with status {response.status_code} - Credentials flagged for verification"
            send_report(error_message)
            
            # Validate no test cases are published and error report is generated
            assert response.status_code != 200, "Test cases should not be published with invalid credentials"

        except Exception as e:
            send_report(f"Test TC-014 failed: {str(e)}")
            raise