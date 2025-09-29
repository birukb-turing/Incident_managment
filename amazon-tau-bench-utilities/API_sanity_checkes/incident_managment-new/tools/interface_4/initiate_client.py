import json
from typing import Any, Dict, Optional
from tau_bench.envs.tool import Tool

class InitiateClient(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any], name: str, registration_number: str, 
               client_type: str, contact_email: str, contact_phone: Optional[str] = None,
               address: Optional[str] = None, country: Optional[str] = None,
               timezone: Optional[str] = None, status: str = "active") -> str:
        
        def generate_id(table: Dict[str, Any]) -> str:
            if not table:
                return "1"
            return str(max(int(k) for k in table.keys()) + 1)
        
        clients = data.get("clients", {})
        
        # Validate client_type
        valid_client_types = ["enterprise", "mid_market", "small_business", "startup"]
        if client_type not in valid_client_types:
            return json.dumps({"error": f"Invalid client_type. Must be one of {valid_client_types}"})
        
        # Validate status
        valid_statuses = ["active", "inactive", "suspended"]
        if status not in valid_statuses:
            return json.dumps({"error": f"Invalid status. Must be one of {valid_statuses}"})
        
        # Check registration_number uniqueness
        for client in clients.values():
            if client.get("registration_number") == registration_number:
                return json.dumps({"error": f"Registration number {registration_number} already exists"})
        
        # Check contact_email uniqueness
        for client in clients.values():
            if client.get("contact_email") == contact_email:
                return json.dumps({"error": f"Contact email {contact_email} already exists"})
        
        client_id = generate_id(clients)
        timestamp = "2025-10-01T00:00:00"
        
        new_client = {
            "client_id": client_id,
            "name": name,
            "registration_number": registration_number,
            "client_type": client_type,
            "contact_email": contact_email,
            "contact_phone": contact_phone,
            "address": address,
            "country": country,
            "timezone": timezone,
            "status": status,
            "created_at": timestamp,
            "updated_at": timestamp
        }
        
        clients[client_id] = new_client
        return json.dumps(new_client)

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "initiate_client",
                "description": "Create a new client record",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "name": {"type": "string", "description": "Client name"},
                        "registration_number": {"type": "string", "description": "Unique registration number"},
                        "client_type": {"type": "string", "description": "Client type (enterprise, mid_market, small_business, startup)"},
                        "contact_email": {"type": "string", "description": "Contact email address"},
                        "contact_phone": {"type": "string", "description": "Contact phone number"},
                        "address": {"type": "string", "description": "Client address"},
                        "country": {"type": "string", "description": "Country"},
                        "timezone": {"type": "string", "description": "Client timezone"},
                        "status": {"type": "string", "description": "Client status (active, inactive, suspended), defaults to active"}
                    },
                    "required": ["name", "registration_number", "client_type", "contact_email"]
                }
            }
        }
