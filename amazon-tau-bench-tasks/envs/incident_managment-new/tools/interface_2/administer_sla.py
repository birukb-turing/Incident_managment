import json
from typing import Any, Dict, Optional
from tau_bench.envs.tool import Tool

class AdministerSla(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any], subscription_id: str, severity_level: str,
               response_time_minutes: int, resolution_time_hours: int,
               availability_target: Optional[float] = None, business_hours_only: bool = False) -> str:
        
        def generate_id(table: Dict[str, Any]) -> str:
            if not table:
                return "1"
            return str(max(int(k) for k in table.keys()) + 1)
        
        slas = data.get("slas", {})
        subscriptions = data.get("subscriptions", {})
        
        # Validate severity_level
        valid_severity_levels = ["P1", "P2", "P3", "P4"]
        if severity_level not in valid_severity_levels:
            return json.dumps({"error": f"Invalid severity_level. Must be one of {valid_severity_levels}"})
        
        # Validate subscription exists
        if subscription_id not in subscriptions:
            return json.dumps({"error": f"Subscription {subscription_id} not found"})
        
        sla_id = generate_id(slas)
        timestamp = "2025-10-01T00:00:00"
        
        new_sla = {
            "sla_id": sla_id,
            "subscription_id": subscription_id,
            "severity_level": severity_level,
            "response_time_minutes": response_time_minutes,
            "resolution_time_hours": resolution_time_hours,
            "availability_target": availability_target,
            "business_hours_only": business_hours_only,
            "created_at": timestamp,
            "updated_at": timestamp
        }
        
        slas[sla_id] = new_sla
        return json.dumps(new_sla)

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "administer_sla",
                "description": "Create or update an SLA for a subscription",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "subscription_id": {"type": "string", "description": "Subscription ID"},
                        "severity_level": {"type": "string", "description": "Severity level (P1, P2, P3, P4)"},
                        "response_time_minutes": {"type": "integer", "description": "Response time in minutes"},
                        "resolution_time_hours": {"type": "integer", "description": "Resolution time in hours"},
                        "availability_target": {"type": "number", "description": "Availability target percentage"},
                        "business_hours_only": {"type": "boolean", "description": "Business hours only (True/False), defaults to False"}
                    },
                    "required": ["subscription_id", "severity_level", "response_time_minutes", "resolution_time_hours"]
                }
            }
        }
