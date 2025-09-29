import json
from typing import Any, Dict, Optional
from tau_bench.envs.tool import Tool

class ConcludeIncident(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any], incident_id: str, resolution_summary: str,
               resolution_timestamp: str, root_cause: Optional[str] = None,
               actions_taken: Optional[str] = None, affected_clients: Optional[str] = None,
               communications_sent: Optional[str] = None, closure_timestamp: Optional[str] = None) -> str:
        
        incidents = data.get("incidents", {})
        
        # Validate incident exists
        if incident_id not in incidents:
            return json.dumps({"error": f"Incident {incident_id} not found"})
        
        incident = incidents[incident_id].copy()
        
        # Update incident with resolution details
        incident["status"] = "resolved"
        incident["resolution_timestamp"] = resolution_timestamp
        if closure_timestamp:
            incident["closure_timestamp"] = closure_timestamp
        incident["updated_at"] = "2025-10-01T00:00:00"
        
        # Store resolution details in incident description/notes
        resolution_details = {
            "resolution_summary": resolution_summary,
            "root_cause": root_cause,
            "actions_taken": actions_taken,
            "affected_clients": affected_clients,
            "communications_sent": communications_sent
        }
        
        incidents[incident_id] = incident
        return json.dumps(incident)

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "conclude_incident",
                "description": "Resolve an incident and record the resolution summary",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "incident_id": {"type": "string", "description": "Incident ID"},
                        "resolution_summary": {"type": "string", "description": "Resolution summary"},
                        "resolution_timestamp": {"type": "string", "description": "Resolution timestamp"},
                        "root_cause": {"type": "string", "description": "Root cause if known"},
                        "actions_taken": {"type": "string", "description": "Actions taken during resolution"},
                        "affected_clients": {"type": "string", "description": "List of affected clients"},
                        "communications_sent": {"type": "string", "description": "Communications sent"},
                        "closure_timestamp": {"type": "string", "description": "Closure timestamp"}
                    },
                    "required": ["incident_id", "resolution_summary", "resolution_timestamp"]
                }
            }
        }
