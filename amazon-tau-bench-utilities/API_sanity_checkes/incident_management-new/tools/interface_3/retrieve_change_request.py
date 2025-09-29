import json
from typing import Any, Dict, Optional
from tau_bench.envs.tool import Tool

class RetrieveChangeRequest(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any], change_id: Optional[str] = None,
               requester_id: Optional[str] = None, status: Optional[str] = None,
               change_type: Optional[str] = None, risk_level: Optional[str] = None,
               incident_id: Optional[str] = None) -> str:
        
        change_requests = data.get("change_requests", {})
        results = []
        
        for change in change_requests.values():
            if change_id and change.get("change_id") != change_id:
                continue
            if requester_id and change.get("requester_id") != requester_id:
                continue
            if status and change.get("status") != status:
                continue
            if change_type and change.get("change_type") != change_type:
                continue
            if risk_level and change.get("risk_level") != risk_level:
                continue
            if incident_id and change.get("incident_id") != incident_id:
                continue
            results.append(change)
        
        return json.dumps(results)

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "retrieve_change_request",
                "description": "Retrieve change requests by filters",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "change_id": {"type": "string", "description": "Filter by change ID"},
                        "requester_id": {"type": "string", "description": "Filter by requester ID"},
                        "status": {"type": "string", "description": "Filter by status (requested, approved, scheduled, implementing, completed, failed, rolled_back)"},
                        "change_type": {"type": "string", "description": "Filter by change type (emergency, standard, normal, routine_maintenance)"},
                        "risk_level": {"type": "string", "description": "Filter by risk level (high, medium, low)"},
                        "incident_id": {"type": "string", "description": "Filter by related incident ID"}
                    },
                    "required": []
                }
            }
        }
