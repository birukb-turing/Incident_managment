import json
from typing import Any, Dict, Optional
from tau_bench.envs.tool import Tool

class InitiateChangeRequest(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any], title: str, change_type: str, risk_level: str,
               description: str, justification: str, requester_id: str,
               approver_id: Optional[str] = None, incident_id: Optional[str] = None,
               problem_id: Optional[str] = None, scheduled_start: Optional[str] = None,
               scheduled_end: Optional[str] = None, status: str = "requested") -> str:
        
        def generate_id(table: Dict[str, Any]) -> str:
            if not table:
                return "1"
            return str(max(int(k) for k in table.keys()) + 1)
        
        change_requests = data.get("change_requests", {})
        users = data.get("users", {})
        incidents = data.get("incidents", {})
        problem_tickets = data.get("problem_tickets", {})
        
        # Validate change_type
        valid_change_types = ["emergency", "standard", "normal", "routine_maintenance"]
        if change_type not in valid_change_types:
            return json.dumps({"error": f"Invalid change_type. Must be one of {valid_change_types}"})
        
        # Validate risk_level
        valid_risk_levels = ["high", "medium", "low"]
        if risk_level not in valid_risk_levels:
            return json.dumps({"error": f"Invalid risk_level. Must be one of {valid_risk_levels}"})
        
        # Validate status
        valid_statuses = ["requested", "approved", "scheduled", "implementing", "completed", "failed", "rolled_back"]
        if status not in valid_statuses:
            return json.dumps({"error": f"Invalid status. Must be one of {valid_statuses}"})
        
        # Validate requester exists
        if requester_id not in users:
            return json.dumps({"error": f"Requester {requester_id} not found"})
        
        # Validate approver if provided
        if approver_id and approver_id not in users:
            return json.dumps({"error": f"Approver {approver_id} not found"})
        
        # Validate incident if provided
        if incident_id and incident_id not in incidents:
            return json.dumps({"error": f"Incident {incident_id} not found"})
        
        # Validate problem if provided
        if problem_id and problem_id not in problem_tickets:
            return json.dumps({"error": f"Problem {problem_id} not found"})
        
        change_id = generate_id(change_requests)
        timestamp = "2025-10-01T00:00:00"
        
        new_change = {
            "change_id": change_id,
            "title": title,
            "change_type": change_type,
            "risk_level": risk_level,
            "description": description,
            "justification": justification,
            "requester_id": requester_id,
            "approver_id": approver_id,
            "incident_id": incident_id,
            "problem_id": problem_id,
            "scheduled_start": scheduled_start,
            "scheduled_end": scheduled_end,
            "actual_start": None,
            "actual_end": None,
            "status": status,
            "created_at": timestamp,
            "updated_at": timestamp
        }
        
        change_requests[change_id] = new_change
        return json.dumps(new_change)

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "initiate_change_request",
                "description": "Create a change request",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "title": {"type": "string", "description": "Change request title"},
                        "change_type": {"type": "string", "description": "Change type (emergency, standard, normal, routine_maintenance)"},
                        "risk_level": {"type": "string", "description": "Risk level (high, medium, low)"},
                        "description": {"type": "string", "description": "Change description"},
                        "justification": {"type": "string", "description": "Change justification"},
                        "requester_id": {"type": "string", "description": "Requester user ID"},
                        "approver_id": {"type": "string", "description": "Approver user ID"},
                        "incident_id": {"type": "string", "description": "Related incident ID"},
                        "problem_id": {"type": "string", "description": "Related problem ID"},
                        "scheduled_start": {"type": "string", "description": "Scheduled start timestamp"},
                        "scheduled_end": {"type": "string", "description": "Scheduled end timestamp"},
                        "status": {"type": "string", "description": "Change status (requested, approved, scheduled, implementing, completed, failed, rolled_back), defaults to requested"}
                    },
                    "required": ["title", "change_type", "risk_level", "description", "justification", "requester_id"]
                }
            }
        }
