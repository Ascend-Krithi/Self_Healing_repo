import pytest
import yaml
from api.api_client import ApiClient
from utils.send_email_report import send_report


class TestRequirementsAgent:
    """Test suite for Requirements Agent - Jira API Integration"""

    @pytest.fixture(autouse=True)
    def setup(self):
        """Setup test configuration"""
        with open('config/config.yaml') as f:
            self.config = yaml.safe_load(f)
        self.api_client = ApiClient(base_url=self.config['jira']['base_url'])

    def test_tc_001_fetch_jira_story_with_valid_credentials(self):
        """TS-001 TC-001: Configure Requirements Agent with valid Jira API credentials"""
        try:
            # Step 1: Configure Requirements Agent with valid Jira API credentials
            headers = {
                'Authorization': f"Bearer {self.config['jira']['api_token']}",
                'Content-Type': 'application/json'
            }
            self.api_client.headers = headers

            # Step 2: Initiate API GET request for user story SCRUM-500
            response = self.api_client.get(f"/rest/api/2/issue/SCRUM-500")

            # Step 3: Validate HTTP 200 response
            assert response.status_code == 200, f"Expected status code 200, got {response.status_code}"

            # Step 4: Validate JSON payload for story description, acceptance criteria, and attachments
            response_data = response.json()
            assert 'fields' in response_data, "Fields not present in response"
            assert 'description' in response_data['fields'], "Description field missing"
            assert 'customfield_acceptance_criteria' in response_data['fields'] or 'acceptance_criteria' in str(response_data), "Acceptance criteria missing"
            assert response_data['fields']['description'] is not None, "Description is empty"

        except Exception as e:
            send_report(f"Test TC-001 failed: {str(e)}")
            raise

    def test_tc_007_expired_jira_api_token(self):
        """TS-007 TC-007: Configure Requirements Agent with expired Jira API token"""
        try:
            # Step 1: Configure Requirements Agent with expired Jira API token
            headers = {
                'Authorization': 'Bearer expired_token_12345',
                'Content-Type': 'application/json'
            }
            self.api_client.headers = headers

            # Step 2: Attempt API GET request to Jira endpoint
            response = self.api_client.get("/rest/api/2/issue/SCRUM-500")

            # Step 3: Validate authentication failure response
            assert response.status_code in [401, 403], f"Expected 401/403, got {response.status_code}"

            # Log error with timestamp and task identification
            error_message = f"Authentication failed with status {response.status_code} - Credentials flagged for renewal"
            send_report(error_message)

        except Exception as e:
            send_report(f"Test TC-007 failed: {str(e)}")
            raise

    def test_tc_010_empty_description_field(self):
        """TS-010 TC-010: Extract Jira story data with empty description field"""
        try:
            # Step 1: Extract Jira story data with empty description field
            headers = {
                'Authorization': f"Bearer {self.config['jira']['api_token']}",
                'Content-Type': 'application/json'
            }
            self.api_client.headers = headers
            response = self.api_client.get("/rest/api/2/issue/SCRUM-EMPTY-DESC")

            # Step 2: Log validation failure and flag story as ambiguous
            if response.status_code == 200:
                response_data = response.json()
                description = response_data.get('fields', {}).get('description', '')
                
                if not description or description.strip() == '':
                    error_message = "Validation failure: Empty description detected - Story flagged as ambiguous"
                    send_report(error_message)
                    
                    # Step 3: Pause pipeline until requirement is completed
                    assert False, "Pipeline paused - No scenario generation occurs"

        except Exception as e:
            send_report(f"Test TC-010 failed: {str(e)}")
            raise

    def test_tc_011_api_timeout_handling(self):
        """TS-011 TC-011: Initiate Jira API request with timeout"""
        try:
            # Step 1: Initiate Jira API request with 30-second timeout
            headers = {
                'Authorization': f"Bearer {self.config['jira']['api_token']}",
                'Content-Type': 'application/json'
            }
            self.api_client.headers = headers
            self.api_client.timeout = 30

            # Step 2: Simulate timeout scenario
            try:
                response = self.api_client.get("/rest/api/2/issue/SCRUM-500")
                assert response.status_code == 200, "Request should succeed or timeout"
            except Exception as timeout_error:
                # Step 3: Log error and initiate retry with exponential backoff
                error_message = f"Timeout exception triggered: {str(timeout_error)} - Initiating retry with exponential backoff"
                send_report(error_message)
                raise

        except Exception as e:
            send_report(f"Test TC-011 failed: {str(e)}")
            raise

    def test_tc_012_malformed_json_response(self):
        """TS-012 TC-012: Receive malformed JSON response from Jira API"""
        try:
            # Step 1: Receive malformed JSON response from Jira API
            headers = {
                'Authorization': f"Bearer {self.config['jira']['api_token']}",
                'Content-Type': 'application/json'
            }
            self.api_client.headers = headers
            response = self.api_client.get("/rest/api/2/issue/MALFORMED-JSON")

            # Step 2: Detect parsing failure and log validation error
            try:
                response_data = response.json()
            except ValueError as json_error:
                error_message = f"JSON parsing failure detected: {str(json_error)} - Data integrity issue documented"
                send_report(error_message)
                
                # Step 3: Document data integrity issue and halt pipeline
                assert False, "Pipeline halted - No further processing until issue is resolved"

        except Exception as e:
            send_report(f"Test TC-012 failed: {str(e)}")
            raise

    def test_tc_013_minimal_description_length(self):
        """TS-013 TC-013: Extract Jira story with 1-character description"""
        try:
            # Step 1: Extract Jira story with 1-character description
            headers = {
                'Authorization': f"Bearer {self.config['jira']['api_token']}",
                'Content-Type': 'application/json'
            }
            self.api_client.headers = headers
            response = self.api_client.get("/rest/api/2/issue/SCRUM-MIN-DESC")

            if response.status_code == 200:
                response_data = response.json()
                description = response_data.get('fields', {}).get('description', '')
                
                # Step 2: Flag description as insufficient for analysis
                if len(description.strip()) <= 1:
                    error_message = "Validation failure: Description too short - Insufficient for analysis"
                    send_report(error_message)
                    
                    # Step 3: Pause pipeline until detailed description is provided
                    assert False, "Pipeline paused - No scenario generation occurs"

        except Exception as e:
            send_report(f"Test TC-013 failed: {str(e)}")
            raise