import json
from typing import Any, Dict, Optional
from tau_bench.envs.tool import Tool

class InitiateClientSubscription(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any], client_id: str, product_id: str,
               subscription_type: str, service_level_tier: str, start_date: str,
               end_date: Optional[str] = None, renewal_date: Optional[str] = None,
               status: str = "active") -> str:
        
        def generate_id(table: Dict[str, Any]) -> str:
            if not table:
                return "1"
            return str(max(int(k) for k in table.keys()) + 1)
        
        subscriptions = data.get("subscriptions", {})
        clients = data.get("clients", {})
        products = data.get("products", {})
        
        # Validate subscription_type
        valid_subscription_types = ["premium", "standard", "basic", "trial"]
        if subscription_type not in valid_subscription_types:
            return json.dumps({"error": f"Invalid subscription_type. Must be one of {valid_subscription_types}"})
        
        # Validate service_level_tier
        valid_service_levels = ["premium", "standard", "basic"]
        if service_level_tier not in valid_service_levels:
            return json.dumps({"error": f"Invalid service_level_tier. Must be one of {valid_service_levels}"})
        
        # Validate status
        valid_statuses = ["active", "expired", "cancelled", "suspended"]
        if status not in valid_statuses:
            return json.dumps({"error": f"Invalid status. Must be one of {valid_statuses}"})
        
        # Validate client exists
        if client_id not in clients:
            return json.dumps({"error": f"Client {client_id} not found"})
        
        # Validate product exists
        if product_id not in products:
            return json.dumps({"error": f"Product {product_id} not found"})
        
        subscription_id = generate_id(subscriptions)
        timestamp = "2025-10-01T00:00:00"
        
        new_subscription = {
            "subscription_id": subscription_id,
            "client_id": client_id,
            "product_id": product_id,
            "subscription_type": subscription_type,
            "service_level_tier": service_level_tier,
            "start_date": start_date,
            "end_date": end_date,
            "renewal_date": renewal_date,
            "status": status,
            "created_at": timestamp,
            "updated_at": timestamp
        }
        
        subscriptions[subscription_id] = new_subscription
        return json.dumps(new_subscription)

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "initiate_client_subscription",
                "description": "Create a client subscription",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "client_id": {"type": "string", "description": "Client ID"},
                        "product_id": {"type": "string", "description": "Product ID"},
                        "subscription_type": {"type": "string", "description": "Subscription type (premium, standard, basic, trial)"},
                        "service_level_tier": {"type": "string", "description": "Service level tier (premium, standard, basic)"},
                        "start_date": {"type": "string", "description": "Start date in format (YYYY-MM-DD)"},
                        "end_date": {"type": "string", "description": "End date in format (YYYY-MM-DD)"},
                        "renewal_date": {"type": "string", "description": "Renewal date in format (YYYY-MM-DD)"},
                        "status": {"type": "string", "description": "Subscription status (active, expired, cancelled, suspended), defaults to active"}
                    },
                    "required": ["client_id", "product_id", "subscription_type", "service_level_tier", "start_date"]
                }
            }
        }
