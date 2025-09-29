import json
from typing import Any, Dict, Optional
from tau_bench.envs.tool import Tool

class RetrieveSubscription(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any], subscription_id: Optional[str] = None,
               client_id: Optional[str] = None, product_id: Optional[str] = None,
               subscription_type: Optional[str] = None, status: Optional[str] = None) -> str:
        
        subscriptions = data.get("subscriptions", {})
        results = []
        
        for subscription in subscriptions.values():
            if subscription_id and subscription.get("subscription_id") != subscription_id:
                continue
            if client_id and subscription.get("client_id") != client_id:
                continue
            if product_id and subscription.get("product_id") != product_id:
                continue
            if subscription_type and subscription.get("subscription_type") != subscription_type:
                continue
            if status and subscription.get("status") != status:
                continue
            results.append(subscription)
        
        return json.dumps(results)

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "retrieve_subscription",
                "description": "Retrieve subscription records by filters",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "subscription_id": {"type": "string", "description": "Filter by subscription ID"},
                        "client_id": {"type": "string", "description": "Filter by client ID"},
                        "product_id": {"type": "string", "description": "Filter by product ID"},
                        "subscription_type": {"type": "string", "description": "Filter by subscription type (premium, standard, basic, trial)"},
                        "status": {"type": "string", "description": "Filter by status (active, expired, cancelled, suspended)"}
                    },
                    "required": []
                }
            }
        }
