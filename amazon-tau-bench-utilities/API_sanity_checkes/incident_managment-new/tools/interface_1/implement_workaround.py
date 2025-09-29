import json
from typing import Any, Dict, Optional
from tau_bench.envs.tool import Tool

class ImplementWorkaround(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any], incident_id: str, description: str,
               effectiveness: str, implementing_user: str, implementation_timestamp: str,
               problem_id: Optional[str] = None, status: str = "active") -> str:
        
        def generate_id(table: Dict[str, Any]) -> str:
            if not table:
                return "1"
            return str(max(int(k) for k in table.keys()) + 1)
        
        workarounds = data.get("workarounds", {})
        incidents = data.get("incidents", {})
        users = data.get("users", {})
        problem_tickets = data.get("problem_tickets", {})
        
        # Validate incident exists
        if incident_id not in incidents:
            return json.dumps({"error": f"Incident {incident_id} not found"})
        
        # Validate implementing user exists
        if implementing_user not in users:
            return json.dumps({"error": f"Implementing user {implementing_user} not found"})
        
        # Validate problem if provided
        if problem_id and problem_id not in problem_tickets:
            return json.dumps({"error": f"Problem {problem_id} not found"})
        
        # Validate effectiveness
        valid_effectiveness = ["complete", "partial", "minimal"]
        if effectiveness not in valid_effectiveness:
            return json.dumps({"error": f"Invalid effectiveness. Must be one of {valid_effectiveness}"})
        
        # Validate status
        valid_statuses = ["active", "superseded", "permanent_fix_applied"]
        if status not in valid_statuses:
            return json.dumps({"error": f"Invalid status. Must be one of {valid_statuses}"})
        
        workaround_id = generate_id(workarounds)
        timestamp = "2025-10-01T00:00:00"
        
        new_workaround = {
            "workaround_id": workaround_id,
            "incident_id": incident_id,
            "problem_id": problem_id,
            "description": description,
            "effectiveness": effectiveness,
            "implementing_user": implementing_user,
            "implementation_timestamp": implementation_timestamp,
            "status": status,
            "created_at": timestamp
        }
        
        workarounds[workaround_id] = new_workaround
        return json.dumps(new_workaround)

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "implement_workaround",
                "description": "Record an implemented workaround",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "incident_id": {"type": "string", "description": "Incident ID"},
                        "description": {"type": "string", "description": "Workaround description"},
                        "effectiveness": {"type": "string", "description": "Effectiveness level (complete, partial, minimal)"},
                        "implementing_user": {"type": "string", "description": "User ID who implemented the workaround"},
                        "implementation_timestamp": {"type": "string", "description": "Implementation timestamp"},
                        "problem_id": {"type": "string", "description": "Related problem ID"},
                        "status": {"type": "string", "description": "Workaround status (active, superseded, permanent_fix_applied), defaults to active"}
                    },
                    "required": ["incident_id", "description", "effectiveness", "implementing_user", "implementation_timestamp"]
                }
            }
        }
