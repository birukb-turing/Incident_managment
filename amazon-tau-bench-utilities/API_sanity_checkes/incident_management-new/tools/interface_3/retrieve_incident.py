import json
from typing import Any, Dict, Optional
from tau_bench.envs.tool import Tool

class RetrieveIncident(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any], incident_id: Optional[str] = None,
               client_id: Optional[str] = None, status: Optional[str] = None,
               severity: Optional[str] = None, assigned_to: Optional[str] = None,
               category: Optional[str] = None) -> str:
        
        incidents = data.get("incidents", {})
        results = []
        
        for incident in incidents.values():
            if incident_id and incident.get("incident_id") != incident_id:
                continue
            if client_id and incident.get("client_id") != client_id:
                continue
            if status and incident.get("status") != status:
                continue
            if severity and incident.get("severity") != severity:
                continue
            if assigned_to and incident.get("assigned_to") != assigned_to:
                continue
            if category and incident.get("category") != category:
                continue
            results.append(incident)
        
        return json.dumps(results)

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "retrieve_incident",
                "description": "Retrieve incident records by filters",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "incident_id": {"type": "string", "description": "Filter by incident ID"},
                        "client_id": {"type": "string", "description": "Filter by client ID"},
                        "status": {"type": "string", "description": "Filter by status (new, in_progress, escalated, resolved, closed)"},
                        "severity": {"type": "string", "description": "Filter by severity (P1, P2, P3, P4)"},
                        "assigned_to": {"type": "string", "description": "Filter by assigned user ID"},
                        "category": {"type": "string", "description": "Filter by category (service_outage, performance_degradation, security_incident, data_issue, user_access, system_error)"}
                    },
                    "required": []
                }
            }
        }
