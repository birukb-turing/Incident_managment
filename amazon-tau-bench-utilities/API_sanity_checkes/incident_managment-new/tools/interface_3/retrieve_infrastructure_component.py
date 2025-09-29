import json
from typing import Any, Dict, Optional
from tau_bench.envs.tool import Tool

class RetrieveInfrastructureComponent(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any], component_id: Optional[str] = None,
               product_id: Optional[str] = None, environment: Optional[str] = None,
               component_type: Optional[str] = None, operational_status: Optional[str] = None) -> str:
        
        components = data.get("infrastructure_components", {})
        results = []
        
        for component in components.values():
            if component_id and component.get("component_id") != component_id:
                continue
            if product_id and component.get("product_id") != product_id:
                continue
            if environment and component.get("environment") != environment:
                continue
            if component_type and component.get("component_type") != component_type:
                continue
            if operational_status and component.get("operational_status") != operational_status:
                continue
            results.append(component)
        
        return json.dumps(results)

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "retrieve_infrastructure_component",
                "description": "Retrieve infrastructure components by filters",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "component_id": {"type": "string", "description": "Filter by component ID"},
                        "product_id": {"type": "string", "description": "Filter by product ID"},
                        "environment": {"type": "string", "description": "Filter by environment (production, staging, development, testing)"},
                        "component_type": {"type": "string", "description": "Filter by component type (server, database, network_device, storage, load_balancer, firewall, monitoring_tool)"},
                        "operational_status": {"type": "string", "description": "Filter by operational status (operational, degraded, offline, maintenance)"}
                    },
                    "required": []
                }
            }
        }
