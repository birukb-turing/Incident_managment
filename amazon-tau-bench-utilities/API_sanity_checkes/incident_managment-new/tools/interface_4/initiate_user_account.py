import json
from typing import Any, Dict, Optional
from tau_bench.envs.tool import Tool

class InitiateUserAccount(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any], first_name: str, last_name: str, email: str,
               role: str, timezone: str, department: Optional[str] = None,
               client_id: Optional[str] = None, vendor_id: Optional[str] = None,
               status: str = "active") -> str:
        
        def generate_id(table: Dict[str, Any]) -> str:
            if not table:
                return "1"
            return str(max(int(k) for k in table.keys()) + 1)
        
        users = data.get("users", {})
        clients = data.get("clients", {})
        vendors = data.get("vendors", {})
        
        # Validate role
        valid_roles = ["incident_manager", "technical_support", "account_manager", 
                      "system_administrator", "executive", "vendor_contact", "client_contact"]
        if role not in valid_roles:
            return json.dumps({"error": f"Invalid role. Must be one of {valid_roles}"})
        
        # Validate status
        valid_statuses = ["active", "inactive", "suspended"]
        if status not in valid_statuses:
            return json.dumps({"error": f"Invalid status. Must be one of {valid_statuses}"})
        
        # Check email uniqueness
        for user in users.values():
            if user.get("email") == email:
                return json.dumps({"error": f"Email {email} already exists"})
        
        # Validate client_id if provided
        if client_id and client_id not in clients:
            return json.dumps({"error": f"Client {client_id} not found"})
        
        # Validate vendor_id if provided  
        if vendor_id and vendor_id not in vendors:
            return json.dumps({"error": f"Vendor {vendor_id} not found"})
        
        user_id = generate_id(users)
        timestamp = "2025-10-01T00:00:00"
        
        new_user = {
            "user_id": user_id,
            "first_name": first_name,
            "last_name": last_name,
            "email": email,
            "role": role,
            "department": department,
            "timezone": timezone,
            "client_id": client_id,
            "vendor_id": vendor_id,
            "status": status,
            "created_at": timestamp,
            "updated_at": timestamp
        }
        
        users[user_id] = new_user
        return json.dumps(new_user)

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "initiate_user_account",
                "description": "Create a new user account",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "first_name": {"type": "string", "description": "User's first name"},
                        "last_name": {"type": "string", "description": "User's last name"},
                        "email": {"type": "string", "description": "Unique email address"},
                        "role": {"type": "string", "description": "User role (incident_manager, technical_support, account_manager, system_administrator, executive, vendor_contact, client_contact)"},
                        "timezone": {"type": "string", "description": "User timezone"},
                        "department": {"type": "string", "description": "Department"},
                        "client_id": {"type": "string", "description": "Associated client ID (for client_contact role)"},
                        "vendor_id": {"type": "string", "description": "Associated vendor ID (for vendor_contact role)"},
                        "status": {"type": "string", "description": "User status (active, inactive, suspended), defaults to active"}
                    },
                    "required": ["first_name", "last_name", "email", "role", "timezone"]
                }
            }
        }
