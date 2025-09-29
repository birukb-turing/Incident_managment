import json
from typing import Any, Dict, Optional
from tau_bench.envs.tool import Tool

class ChronicleCommunication(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any], incident_id: str, sender_id: str,
               recipient_type: str, communication_type: str, delivery_method: str,
               message_summary: str, recipient_id: Optional[str] = None,
               delivery_status: str = "pending", sent_timestamp: Optional[str] = None) -> str:
        
        def generate_id(table: Dict[str, Any]) -> str:
            if not table:
                return "1"
            return str(max(int(k) for k in table.keys()) + 1)
        
        communications = data.get("communications", {})
        incidents = data.get("incidents", {})
        users = data.get("users", {})
        
        # Validate incident exists
        if incident_id not in incidents:
            return json.dumps({"error": f"Incident {incident_id} not found"})
        
        # Validate sender exists
        if sender_id not in users:
            return json.dumps({"error": f"Sender {sender_id} not found"})
        
        # Validate recipient if provided
        if recipient_id and recipient_id not in users:
            return json.dumps({"error": f"Recipient {recipient_id} not found"})
        
        # Validate recipient_type
        valid_recipient_types = ["client", "vendor", "internal_team", "management", "all_users"]
        if recipient_type not in valid_recipient_types:
            return json.dumps({"error": f"Invalid recipient_type. Must be one of {valid_recipient_types}"})
        
        # Validate communication_type
        valid_communication_types = ["status_update", "escalation_notice", "resolution_notice", "general_info"]
        if communication_type not in valid_communication_types:
            return json.dumps({"error": f"Invalid communication_type. Must be one of {valid_communication_types}"})
        
        # Validate delivery_method
        valid_delivery_methods = ["email", "sms", "phone", "in_app", "dashboard"]
        if delivery_method not in valid_delivery_methods:
            return json.dumps({"error": f"Invalid delivery_method. Must be one of {valid_delivery_methods}"})
        
        # Validate delivery_status
        valid_delivery_statuses = ["pending", "sent", "delivered", "failed"]
        if delivery_status not in valid_delivery_statuses:
            return json.dumps({"error": f"Invalid delivery_status. Must be one of {valid_delivery_statuses}"})
        
        communication_id = generate_id(communications)
        timestamp = "2025-10-01T00:00:00"
        
        new_communication = {
            "communication_id": communication_id,
            "incident_id": incident_id,
            "sender_id": sender_id,
            "recipient_id": recipient_id,
            "recipient_type": recipient_type,
            "communication_type": communication_type,
            "delivery_method": delivery_method,
            "message_summary": message_summary,
            "delivery_status": delivery_status,
            "sent_timestamp": sent_timestamp,
            "created_at": timestamp
        }
        
        communications[communication_id] = new_communication
        return json.dumps(new_communication)

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "chronicle_communication",
                "description": "Record a communication linked to an incident",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "incident_id": {"type": "string", "description": "Incident ID"},
                        "sender_id": {"type": "string", "description": "Sender user ID"},
                        "recipient_type": {"type": "string", "description": "Recipient type (client, vendor, internal_team, management, all_users)"},
                        "communication_type": {"type": "string", "description": "Communication type (status_update, escalation_notice, resolution_notice, general_info)"},
                        "delivery_method": {"type": "string", "description": "Delivery method (email, sms, phone, in_app, dashboard)"},
                        "message_summary": {"type": "string", "description": "Message summary"},
                        "recipient_id": {"type": "string", "description": "Specific recipient user ID"},
                        "delivery_status": {"type": "string", "description": "Delivery status (pending, sent, delivered, failed), defaults to pending"},
                        "sent_timestamp": {"type": "string", "description": "Sent timestamp"}
                    },
                    "required": ["incident_id", "sender_id", "recipient_type", "communication_type", "delivery_method", "message_summary"]
                }
            }
        }
