import json
from typing import Any, Dict, Optional
from tau_bench.envs.tool import Tool

class AdministerIncidentEscalation(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any], incident_id: str, escalated_to: str,
               escalated_by: str, escalation_level: str, reason: str,
               escalation_timestamp: str, acknowledged_timestamp: Optional[str] = None,
               status: str = "pending") -> str:
        
        def generate_id(table: Dict[str, Any]) -> str:
            if not table:
                return "1"
            return str(max(int(k) for k in table.keys()) + 1)
        
        escalations = data.get("escalations", {})
        incidents = data.get("incidents", {})
        users = data.get("users", {})
        
        # Validate incident exists
        if incident_id not in incidents:
            return json.dumps({"error": f"Incident {incident_id} not found"})
        
        # Validate users exist
        if escalated_to not in users:
            return json.dumps({"error": f"Escalated to user {escalated_to} not found"})
        if escalated_by not in users:
            return json.dumps({"error": f"Escalated by user {escalated_by} not found"})
        
        # Validate escalation_level
        valid_levels = ["level_1", "level_2", "level_3", "management"]
        if escalation_level not in valid_levels:
            return json.dumps({"error": f"Invalid escalation_level. Must be one of {valid_levels}"})
        
        # Validate status
        valid_statuses = ["pending", "acknowledged", "resolved"]
        if status not in valid_statuses:
            return json.dumps({"error": f"Invalid status. Must be one of {valid_statuses}"})
        
        escalation_id = generate_id(escalations)
        timestamp = "2025-10-01T00:00:00"
        
        new_escalation = {
            "escalation_id": escalation_id,
            "incident_id": incident_id,
            "escalated_to": escalated_to,
            "escalated_by": escalated_by,
            "escalation_level": escalation_level,
            "reason": reason,
            "escalation_timestamp": escalation_timestamp,
            "acknowledged_timestamp": acknowledged_timestamp,
            "status": status,
            "created_at": timestamp
        }
        
        escalations[escalation_id] = new_escalation
        return json.dumps(new_escalation)

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "administer_incident_escalation",
                "description": "Record an incident escalation",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "incident_id": {"type": "string", "description": "Incident ID"},
                        "escalated_to": {"type": "string", "description": "User ID escalated to"},
                        "escalated_by": {"type": "string", "description": "User ID who escalated"},
                        "escalation_level": {"type": "string", "description": "Escalation level (level_1, level_2, level_3, management)"},
                        "reason": {"type": "string", "description": "Escalation reason"},
                        "escalation_timestamp": {"type": "string", "description": "Escalation timestamp"},
                        "acknowledged_timestamp": {"type": "string", "description": "Acknowledged timestamp"},
                        "status": {"type": "string", "description": "Escalation status (pending, acknowledged, resolved), defaults to pending"}
                    },
                    "required": ["incident_id", "escalated_to", "escalated_by", "escalation_level", "reason", "escalation_timestamp"]
                }
            }
        }
