import json
from typing import Any, Dict, Optional
from tau_bench.envs.tool import Tool

class AdministerUserPermissions(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any], user_id: str, role: Optional[str] = None,
               status: Optional[str] = None, client_id: Optional[str] = None,
               vendor_id: Optional[str] = None) -> str:
        
        users = data.get("users", {})
        clients = data.get("clients", {})
        vendors = data.get("vendors", {})
        
        # Validate user exists
        if user_id not in users:
            return json.dumps({"error": f"User {user_id} not found"})
        
        user = users[user_id].copy()
        
        # Validate role if provided
        if role is not None:
            valid_roles = ["incident_manager", "technical_support", "account_manager", 
                          "system_administrator", "executive", "vendor_contact", "client_contact"]
            if role not in valid_roles:
                return json.dumps({"error": f"Invalid role. Must be one of {valid_roles}"})
            user["role"] = role
        
        # Validate status if provided
        if status is not None:
            valid_statuses = ["active", "inactive", "suspended"]
            if status not in valid_statuses:
                return json.dumps({"error": f"Invalid status. Must be one of {valid_statuses}"})
            user["status"] = status
        
        # Validate client_id if provided
        if client_id is not None and client_id not in clients:
            return json.dumps({"error": f"Client {client_id} not found"})
        if client_id is not None:
            user["client_id"] = client_id
        
        # Validate vendor_id if provided
        if vendor_id is not None and vendor_id not in vendors:
            return json.dumps({"error": f"Vendor {vendor_id} not found"})
        if vendor_id is not None:
            user["vendor_id"] = vendor_id
        
        user["updated_at"] = "2025-10-01T00:00:00"
        users[user_id] = user
        
        return json.dumps(user)

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "administer_user_permissions",
                "description": "Update a user's role, status, or associations",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "user_id": {"type": "string", "description": "ID of the user to update"},
                        "role": {"type": "string", "description": "New user role (incident_manager, technical_support, account_manager, system_administrator, executive, vendor_contact, client_contact)"},
                        "status": {"type": "string", "description": "New status (active, inactive, suspended)"},
                        "client_id": {"type": "string", "description": "New client association"},
                        "vendor_id": {"type": "string", "description": "New vendor association"}
                    },
                    "required": ["user_id"]
                }
            }
        }
