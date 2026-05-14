import pytest
import yaml
from api.api_client import ApiClient
from utils.send_email_report import send_report


class TestVersionControl:
    """Test suite for Version Control and Change Management"""

    @pytest.fixture(autouse=True)
    def setup(self):
        """Setup test configuration"""
        with open('config/config.yaml') as f:
            self.config = yaml.safe_load(f)
        self.api_client = ApiClient(base_url=self.config['version_control']['base_url'])

    def test_tc_006_incremental_update_handling(self):
        """TS-006 TC-006: Detect changes in Jira story after initial publication"""
        try:
            # Step 1: Detect changes in Jira story after initial publication
            change_detection_payload = {
                'story_id': 'SCRUM-500',
                'previous_version': '1.0',
                'current_version': '1.1'
            }
            
            response = self.api_client.post('/api/version-control/detect-changes', json=change_detection_payload)
            assert response.status_code == 200, f"Expected 200, got {response.status_code}"
            
            response_data = response.json()
            
            # Step 2: Identify and update only impacted test cases
            if response_data.get('changes_detected'):
                assert 'impacted_test_cases' in response_data, "Impacted test cases not identified"
                
                # Validate only modified portions are updated; unchanged content is preserved
                impacted_cases = response_data['impacted_test_cases']
                for case in impacted_cases:
                    assert 'test_case_id' in case, "Test case ID missing"
                    assert 'changes' in case, "Changes not documented"
                
                # Step 3: Track changes with version control
                assert 'version_history' in response_data, "Version history not updated"
                assert response_data.get('test_coverage_maintained', False), "Test coverage should be maintained"

        except Exception as e:
            send_report(f"Test TC-006 failed: {str(e)}")
            raise

    def test_tc_015_end_to_end_traceability(self):
        """TS-015 TC-015: Process Jira story through complete pipeline with traceability"""
        try:
            # Step 1: Process Jira story through complete pipeline from ingestion to publication
            pipeline_payload = {
                'story_id': 'SCRUM-500',
                'description': 'End-to-end feature',
                'acceptance_criteria': ['AC1', 'AC2']
            }
            
            response = self.api_client.post('/api/pipeline/execute', json=pipeline_payload)
            assert response.status_code == 200, f"Expected 200, got {response.status_code}"
            
            response_data = response.json()
            
            # Step 2: Maintain direct mapping of each test case to original requirement
            assert 'traceability_links' in response_data, "Traceability links not present"
            traceability = response_data['traceability_links']
            
            for link in traceability:
                assert 'requirement_id' in link, "Requirement ID missing"
                assert 'test_case_id' in link, "Test case ID missing"
                assert link['requirement_id'] == pipeline_payload['story_id'], "Traceability link broken"
            
            # Step 3: Document audit trail and version control for all pipeline stages
            assert 'audit_trail' in response_data, "Audit trail not documented"
            assert 'coverage_analysis' in response_data, "Coverage analysis not available"
            
            audit_trail = response_data['audit_trail']
            assert len(audit_trail) > 0, "Audit trail is empty"
            
            for stage in audit_trail:
                assert 'stage_name' in stage, "Stage name missing"
                assert 'timestamp' in stage, "Timestamp missing"
                assert 'status' in stage, "Status missing"

        except Exception as e:
            send_report(f"Test TC-015 failed: {str(e)}")
            raise