import json
from typing import Any, Dict, Optional
from tau_bench.envs.tool import Tool

class AdministerInfrastructureComponent(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any], name: str, component_type: str, 
               product_id: str, environment: str, location: Optional[str] = None,
               ip_address: Optional[str] = None, operational_status: str = "operational") -> str:
        
        def generate_id(table: Dict[str, Any]) -> str:
            if not table:
                return "1"
            return str(max(int(k) for k in table.keys()) + 1)
        
        components = data.get("infrastructure_components", {})
        products = data.get("products", {})
        
        # Validate component_type
        valid_component_types = ["server", "database", "network_device", "storage", 
                                "load_balancer", "firewall", "monitoring_tool"]
        if component_type not in valid_component_types:
            return json.dumps({"error": f"Invalid component_type. Must be one of {valid_component_types}"})
        
        # Validate environment
        valid_environments = ["production", "staging", "development", "testing"]
        if environment not in valid_environments:
            return json.dumps({"error": f"Invalid environment. Must be one of {valid_environments}"})
        
        # Validate operational_status
        valid_statuses = ["operational", "degraded", "offline", "maintenance"]
        if operational_status not in valid_statuses:
            return json.dumps({"error": f"Invalid operational_status. Must be one of {valid_statuses}"})
        
        # Validate product exists
        if product_id not in products:
            return json.dumps({"error": f"Product {product_id} not found"})
        
        component_id = generate_id(components)
        timestamp = "2025-10-01T00:00:00"
        
        new_component = {
            "component_id": component_id,
            "name": name,
            "component_type": component_type,
            "product_id": product_id,
            "environment": environment,
            "location": location,
            "ip_address": ip_address,
            "operational_status": operational_status,
            "created_at": timestamp,
            "updated_at": timestamp
        }
        
        components[component_id] = new_component
        return json.dumps(new_component)

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "administer_infrastructure_component",
                "description": "Create or update an infrastructure component",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "name": {"type": "string", "description": "Component name"},
                        "component_type": {"type": "string", "description": "Component type (server, database, network_device, storage, load_balancer, firewall, monitoring_tool)"},
                        "product_id": {"type": "string", "description": "Associated product ID"},
                        "environment": {"type": "string", "description": "Environment (production, staging, development, testing)"},
                        "location": {"type": "string", "description": "Physical location"},
                        "ip_address": {"type": "string", "description": "IP address"},
                        "operational_status": {"type": "string", "description": "Operational status (operational, degraded, offline, maintenance), defaults to operational"}
                    },
                    "required": ["name", "component_type", "product_id", "environment"]
                }
            }
        }
