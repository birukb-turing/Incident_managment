import json
from typing import Any, Dict, Optional
from tau_bench.envs.tool import Tool

class RetrieveUser(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any], user_id: Optional[str] = None,
               email: Optional[str] = None, role: Optional[str] = None,
               status: Optional[str] = None, client_id: Optional[str] = None,
               vendor_id: Optional[str] = None) -> str:
        
        users = data.get("users", {})
        results = []
        
        for user in users.values():
            if user_id and user.get("user_id") != user_id:
                continue
            if email and user.get("email", "").lower() != email.lower():
                continue
            if role and user.get("role") != role:
                continue
            if status and user.get("status") != status:
                continue
            if client_id and user.get("client_id") != client_id:
                continue
            if vendor_id and user.get("vendor_id") != vendor_id:
                continue
            results.append(user)
        
        return json.dumps(results)

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "retrieve_user",
                "description": "Retrieve user records by filters",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "user_id": {"type": "string", "description": "Filter by user ID"},
                        "email": {"type": "string", "description": "Filter by email address"},
                        "role": {"type": "string", "description": "Filter by role (incident_manager, technical_support, account_manager, system_administrator, executive, vendor_contact, client_contact)"},
                        "status": {"type": "string", "description": "Filter by status (active, inactive, suspended)"},
                        "client_id": {"type": "string", "description": "Filter by client association"},
                        "vendor_id": {"type": "string", "description": "Filter by vendor association"}
                    },
                    "required": []
                }
            }
        }
