import json
from typing import Any, Dict, Optional
from tau_bench.envs.tool import Tool

class AdministerRollbackRequest(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any], original_change_id: str, requesting_user: str,
               justification: str, rollback_scope: str, incident_id: Optional[str] = None,
               approval_required: bool = True, approved_by: Optional[str] = None,
               status: str = "requested") -> str:
        
        def generate_id(table: Dict[str, Any]) -> str:
            if not table:
                return "1"
            return str(max(int(k) for k in table.keys()) + 1)
        
        rollback_requests = data.get("rollback_requests", {})
        change_requests = data.get("change_requests", {})
        users = data.get("users", {})
        incidents = data.get("incidents", {})
        
        # Validate original change exists
        if original_change_id not in change_requests:
            return json.dumps({"error": f"Original change {original_change_id} not found"})
        
        # Validate requesting user exists
        if requesting_user not in users:
            return json.dumps({"error": f"Requesting user {requesting_user} not found"})
        
        # Validate approver if provided
        if approved_by and approved_by not in users:
            return json.dumps({"error": f"Approver {approved_by} not found"})
        
        # Validate incident if provided
        if incident_id and incident_id not in incidents:
            return json.dumps({"error": f"Incident {incident_id} not found"})
        
        # Validate rollback_scope
        valid_scopes = ["full", "partial", "specific_components"]
        if rollback_scope not in valid_scopes:
            return json.dumps({"error": f"Invalid rollback_scope. Must be one of {valid_scopes}"})
        
        # Validate status
        valid_statuses = ["requested", "approved", "scheduled", "completed", "failed"]
        if status not in valid_statuses:
            return json.dumps({"error": f"Invalid status. Must be one of {valid_statuses}"})
        
        rollback_id = generate_id(rollback_requests)
        timestamp = "2025-10-01T00:00:00"
        
        new_rollback = {
            "rollback_id": rollback_id,
            "original_change_id": original_change_id,
            "requesting_user": requesting_user,
            "incident_id": incident_id,
            "justification": justification,
            "rollback_scope": rollback_scope,
            "approval_required": approval_required,
            "approved_by": approved_by,
            "status": status,
            "created_at": timestamp,
            "updated_at": timestamp
        }
        
        rollback_requests[rollback_id] = new_rollback
        return json.dumps(new_rollback)

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "administer_rollback_request",
                "description": "Record a rollback request",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "original_change_id": {"type": "string", "description": "Original change ID to rollback"},
                        "requesting_user": {"type": "string", "description": "User ID requesting rollback"},
                        "justification": {"type": "string", "description": "Rollback justification"},
                        "rollback_scope": {"type": "string", "description": "Rollback scope (full, partial, specific_components)"},
                        "incident_id": {"type": "string", "description": "Related incident ID"},
                        "approval_required": {"type": "boolean", "description": "Whether approval is required (True/False), defaults to True"},
                        "approved_by": {"type": "string", "description": "Approver user ID"},
                        "status": {"type": "string", "description": "Rollback status (requested, approved, scheduled, completed, failed), defaults to requested"}
                    },
                    "required": ["original_change_id", "requesting_user", "justification", "rollback_scope"]
                }
            }
        }
