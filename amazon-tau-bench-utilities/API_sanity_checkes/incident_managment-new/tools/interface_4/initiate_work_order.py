import json
from typing import Any, Dict, Optional
from tau_bench.envs.tool import Tool

class InitiateWorkOrder(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any], title: str, work_type: str, priority: str,
               description: str, assigned_to: str, incident_id: Optional[str] = None,
               change_id: Optional[str] = None, component_id: Optional[str] = None,
               estimated_hours: Optional[float] = None, actual_hours: Optional[float] = None,
               status: str = "assigned") -> str:
        
        def generate_id(table: Dict[str, Any]) -> str:
            if not table:
                return "1"
            return str(max(int(k) for k in table.keys()) + 1)
        
        work_orders = data.get("work_orders", {})
        users = data.get("users", {})
        incidents = data.get("incidents", {})
        changes = data.get("change_requests", {})
        components = data.get("infrastructure_components", {})
        
        # Validate work_type
        valid_work_types = ["installation", "maintenance", "repair", "upgrade", "configuration", "inspection"]
        if work_type not in valid_work_types:
            return json.dumps({"error": f"Invalid work_type. Must be one of {valid_work_types}"})
        
        # Validate priority
        valid_priorities = ["urgent", "high", "normal", "low"]
        if priority not in valid_priorities:
            return json.dumps({"error": f"Invalid priority. Must be one of {valid_priorities}"})
        
        # Validate status
        valid_statuses = ["assigned", "in_progress", "completed", "cancelled"]
        if status not in valid_statuses:
            return json.dumps({"error": f"Invalid status. Must be one of {valid_statuses}"})
        
        # Validate assigned user exists
        if assigned_to not in users:
            return json.dumps({"error": f"Assigned user {assigned_to} not found"})
        
        # Validate incident if provided
        if incident_id and incident_id not in incidents:
            return json.dumps({"error": f"Incident {incident_id} not found"})
        
        # Validate change if provided
        if change_id and change_id not in changes:
            return json.dumps({"error": f"Change {change_id} not found"})
        
        # Validate component if provided
        if component_id and component_id not in components:
            return json.dumps({"error": f"Component {component_id} not found"})
        
        work_order_id = generate_id(work_orders)
        timestamp = "2025-10-01T00:00:00"
        
        new_work_order = {
            "work_order_id": work_order_id,
            "title": title,
            "work_type": work_type,
            "priority": priority,
            "description": description,
            "assigned_to": assigned_to,
            "incident_id": incident_id,
            "change_id": change_id,
            "component_id": component_id,
            "estimated_hours": estimated_hours,
            "actual_hours": actual_hours,
            "status": status,
            "created_at": timestamp,
            "updated_at": timestamp
        }
        
        work_orders[work_order_id] = new_work_order
        return json.dumps(new_work_order)

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "initiate_work_order",
                "description": "Create a work order",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "title": {"type": "string", "description": "Work order title"},
                        "work_type": {"type": "string", "description": "Work type (installation, maintenance, repair, upgrade, configuration, inspection)"},
                        "priority": {"type": "string", "description": "Priority level (urgent, high, normal, low)"},
                        "description": {"type": "string", "description": "Work order description"},
                        "assigned_to": {"type": "string", "description": "Assigned user ID"},
                        "incident_id": {"type": "string", "description": "Related incident ID"},
                        "change_id": {"type": "string", "description": "Related change ID"},
                        "component_id": {"type": "string", "description": "Affected component ID"},
                        "estimated_hours": {"type": "number", "description": "Estimated hours"},
                        "actual_hours": {"type": "number", "description": "Actual hours"},
                        "status": {"type": "string", "description": "Work order status (assigned, in_progress, completed, cancelled), defaults to assigned"}
                    },
                    "required": ["title", "work_type", "priority", "description", "assigned_to"]
                }
            }
        }
