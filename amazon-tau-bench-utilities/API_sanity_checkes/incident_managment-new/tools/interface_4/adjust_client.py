import json
from typing import Any, Dict, Optional
from tau_bench.envs.tool import Tool

class AdjustClient(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any], client_id: str, name: Optional[str] = None,
               registration_number: Optional[str] = None, client_type: Optional[str] = None,
               contact_email: Optional[str] = None, contact_phone: Optional[str] = None,
               address: Optional[str] = None, country: Optional[str] = None,
               timezone: Optional[str] = None, status: Optional[str] = None) -> str:
        
        clients = data.get("clients", {})
        
        # Validate client exists
        if client_id not in clients:
            return json.dumps({"error": f"Client {client_id} not found"})
        
        client = clients[client_id].copy()
        
        # Validate client_type if provided
        if client_type is not None:
            valid_client_types = ["enterprise", "mid_market", "small_business", "startup"]
            if client_type not in valid_client_types:
                return json.dumps({"error": f"Invalid client_type. Must be one of {valid_client_types}"})
            client["client_type"] = client_type
        
        # Validate status if provided
        if status is not None:
            valid_statuses = ["active", "inactive", "suspended"]
            if status not in valid_statuses:
                return json.dumps({"error": f"Invalid status. Must be one of {valid_statuses}"})
            client["status"] = status
        
        # Check registration_number uniqueness if changed
        if registration_number is not None and registration_number != client.get("registration_number"):
            for other_client in clients.values():
                if other_client.get("registration_number") == registration_number:
                    return json.dumps({"error": f"Registration number {registration_number} already exists"})
            client["registration_number"] = registration_number
        
        # Check contact_email uniqueness if changed
        if contact_email is not None and contact_email != client.get("contact_email"):
            for other_client in clients.values():
                if other_client.get("contact_email") == contact_email:
                    return json.dumps({"error": f"Contact email {contact_email} already exists"})
            client["contact_email"] = contact_email
        
        # Update other fields
        if name is not None:
            client["name"] = name
        if contact_phone is not None:
            client["contact_phone"] = contact_phone
        if address is not None:
            client["address"] = address
        if country is not None:
            client["country"] = country
        if timezone is not None:
            client["timezone"] = timezone
        
        client["updated_at"] = "2025-10-01T00:00:00"
        clients[client_id] = client
        
        return json.dumps(client)

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "adjust_client",
                "description": "Update an existing client record",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "client_id": {"type": "string", "description": "ID of the client to update"},
                        "name": {"type": "string", "description": "Client name"},
                        "registration_number": {"type": "string", "description": "Unique registration number"},
                        "client_type": {"type": "string", "description": "Client type (enterprise, mid_market, small_business, startup)"},
                        "contact_email": {"type": "string", "description": "Contact email address"},
                        "contact_phone": {"type": "string", "description": "Contact phone number"},
                        "address": {"type": "string", "description": "Client address"},
                        "country": {"type": "string", "description": "Country"},
                        "timezone": {"type": "string", "description": "Client timezone"},
                        "status": {"type": "string", "description": "Client status (active, inactive, suspended)"}
                    },
                    "required": ["client_id"]
                }
            }
        }
