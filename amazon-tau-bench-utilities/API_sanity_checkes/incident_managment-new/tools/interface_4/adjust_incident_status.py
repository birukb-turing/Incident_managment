import json
from typing import Any, Dict, Optional
from tau_bench.envs.tool import Tool

class AdjustIncidentStatus(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any], incident_id: str, status: Optional[str] = None,
               assigned_to: Optional[str] = None, severity: Optional[str] = None,
               impact: Optional[str] = None, resolution_timestamp: Optional[str] = None,
               closure_timestamp: Optional[str] = None) -> str:
        
        incidents = data.get("incidents", {})
        users = data.get("users", {})
        
        # Validate incident exists
        if incident_id not in incidents:
            return json.dumps({"error": f"Incident {incident_id} not found"})
        
        incident = incidents[incident_id].copy()
        
        # Validate status if provided
        if status is not None:
            valid_statuses = ["new", "in_progress", "escalated", "resolved", "closed"]
            if status not in valid_statuses:
                return json.dumps({"error": f"Invalid status. Must be one of {valid_statuses}"})
            incident["status"] = status
        
        # Validate severity if provided
        if severity is not None:
            valid_severities = ["P1", "P2", "P3", "P4"]
            if severity not in valid_severities:
                return json.dumps({"error": f"Invalid severity. Must be one of {valid_severities}"})
            incident["severity"] = severity
        
        # Validate impact if provided
        if impact is not None:
            valid_impacts = ["critical", "high", "medium", "low"]
            if impact not in valid_impacts:
                return json.dumps({"error": f"Invalid impact. Must be one of {valid_impacts}"})
            incident["impact"] = impact
        
        # Validate assigned_to if provided
        if assigned_to is not None and assigned_to not in users:
            return json.dumps({"error": f"Assigned user {assigned_to} not found"})
        if assigned_to is not None:
            incident["assigned_to"] = assigned_to
        
        # Update timestamps if provided
        if resolution_timestamp is not None:
            incident["resolution_timestamp"] = resolution_timestamp
        if closure_timestamp is not None:
            incident["closure_timestamp"] = closure_timestamp
        
        incident["updated_at"] = "2025-10-01T00:00:00"
        incidents[incident_id] = incident
        
        return json.dumps(incident)

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "adjust_incident_status",
                "description": "Update incident status or details",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "incident_id": {"type": "string", "description": "Incident ID"},
                        "status": {"type": "string", "description": "New status (new, in_progress, escalated, resolved, closed)"},
                        "assigned_to": {"type": "string", "description": "New assigned user ID"},
                        "severity": {"type": "string", "description": "New severity (P1, P2, P3, P4)"},
                        "impact": {"type": "string", "description": "New impact (critical, high, medium, low)"},
                        "resolution_timestamp": {"type": "string", "description": "Resolution timestamp"},
                        "closure_timestamp": {"type": "string", "description": "Closure timestamp"}
                    },
                    "required": ["incident_id"]
                }
            }
        }
