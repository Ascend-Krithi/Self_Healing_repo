import pytest
import yaml
from api.api_client import ApiClient
from utils.send_email_report import send_report


class TestFigmaIntegration:
    """Test suite for Figma Integration - Design Specifications Extraction"""

    @pytest.fixture(autouse=True)
    def setup(self):
        """Setup test configuration"""
        with open('config/config.yaml') as f:
            self.config = yaml.safe_load(f)
        self.api_client = ApiClient(base_url=self.config['figma']['base_url'])

    def test_tc_008_invalid_figma_api_key(self):
        """TS-008 TC-008: Attempt to extract Figma design specifications with invalid API key"""
        try:
            # Step 1: Attempt to extract Figma design specifications with invalid API key
            headers = {
                'X-Figma-Token': 'invalid_figma_api_key_12345'
            }
            self.api_client.headers = headers
            
            response = self.api_client.get('/v1/files/FIGMA-FILE-KEY')
            
            # Step 2: Figma extraction fails with error
            assert response.status_code in [401, 403], f"Expected 401/403, got {response.status_code}"
            
            # Step 3: Log error and impact assessment
            error_message = f"Figma extraction failed with status {response.status_code} - Missing data source documented"
            send_report(error_message)
            
            # Step 4: Continue pipeline using only Jira data
            # Validate test scenarios are generated without design specifications
            fallback_payload = {
                'data_source': 'jira_only',
                'figma_available': False
            }
            
            fallback_response = self.api_client.post(
                f"{self.config['planner_agent']['base_url']}/api/planner/generate-scenarios",
                json=fallback_payload
            )
            
            # Pipeline should continue without Figma data
            assert fallback_response.status_code in [200, 202], "Pipeline should continue with Jira data only"

        except Exception as e:
            send_report(f"Test TC-008 failed: {str(e)}")
            raise