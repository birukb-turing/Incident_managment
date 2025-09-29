import json
from typing import Any, Dict, Optional
from tau_bench.envs.tool import Tool

class ConstructIncidentReport(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any], incident_id: str, report_type: str,
               generated_by: str, report_period_start: Optional[str] = None,
               report_period_end: Optional[str] = None, status: str = "draft") -> str:
        
        def generate_id(table: Dict[str, Any]) -> str:
            if not table:
                return "1"
            return str(max(int(k) for k in table.keys()) + 1)
        
        reports = data.get("incident_reports", {})
        incidents = data.get("incidents", {})
        users = data.get("users", {})
        
        # Validate incident exists
        if incident_id not in incidents:
            return json.dumps({"error": f"Incident {incident_id} not found"})
        
        # Validate generating user exists
        if generated_by not in users:
            return json.dumps({"error": f"Generating user {generated_by} not found"})
        
        # Validate report_type
        valid_report_types = ["status_report", "post_incident_report", "executive_summary", "client_communication"]
        if report_type not in valid_report_types:
            return json.dumps({"error": f"Invalid report_type. Must be one of {valid_report_types}"})
        
        # Validate status
        valid_statuses = ["draft", "completed", "reviewed", "distributed"]
        if status not in valid_statuses:
            return json.dumps({"error": f"Invalid status. Must be one of {valid_statuses}"})
        
        report_id = generate_id(reports)
        timestamp = "2025-10-01T00:00:00"
        
        new_report = {
            "report_id": report_id,
            "incident_id": incident_id,
            "report_type": report_type,
            "generated_by": generated_by,
            "report_period_start": report_period_start,
            "report_period_end": report_period_end,
            "status": status,
            "created_at": timestamp
        }
        
        reports[report_id] = new_report
        return json.dumps(new_report)

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "construct_incident_report",
                "description": "Generate an incident report record",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "incident_id": {"type": "string", "description": "Incident ID"},
                        "report_type": {"type": "string", "description": "Report type (status_report, post_incident_report, executive_summary, client_communication)"},
                        "generated_by": {"type": "string", "description": "User ID generating the report"},
                        "report_period_start": {"type": "string", "description": "Report period start timestamp"},
                        "report_period_end": {"type": "string", "description": "Report period end timestamp"},
                        "status": {"type": "string", "description": "Report status (draft, completed, reviewed, distributed), defaults to draft"}
                    },
                    "required": ["incident_id", "report_type", "generated_by"]
                }
            }
        }
