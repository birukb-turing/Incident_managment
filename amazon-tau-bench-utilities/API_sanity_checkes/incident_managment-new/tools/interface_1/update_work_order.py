import json
from typing import Any, Dict, Optional
from tau_bench.envs.tool import Tool

class UpdateWorkOrder(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any], work_order_id: str, status: Optional[str] = None,
               actual_hours: Optional[float] = None, estimated_hours: Optional[float] = None,
               assigned_to: Optional[str] = None, priority: Optional[str] = None) -> str:
        
        work_orders = data.get("work_orders", {})
        users = data.get("users", {})
        
        # Validate work order exists
        if work_order_id not in work_orders:
            return json.dumps({"error": f"Work order {work_order_id} not found"})
        
        work_order = work_orders[work_order_id].copy()
        
        # Validate status if provided
        if status is not None:
            valid_statuses = ["assigned", "in_progress", "completed", "cancelled"]
            if status not in valid_statuses:
                return json.dumps({"error": f"Invalid status. Must be one of {valid_statuses}"})
            work_order["status"] = status
        
        # Validate priority if provided
        if priority is not None:
            valid_priorities = ["urgent", "high", "normal", "low"]
            if priority not in valid_priorities:
                return json.dumps({"error": f"Invalid priority. Must be one of {valid_priorities}"})
            work_order["priority"] = priority
        
        # Validate assigned_to if provided
        if assigned_to is not None and assigned_to not in users:
            return json.dumps({"error": f"Assigned user {assigned_to} not found"})
        if assigned_to is not None:
            work_order["assigned_to"] = assigned_to
        
        # Update hours if provided
        if actual_hours is not None:
            work_order["actual_hours"] = actual_hours
        if estimated_hours is not None:
            work_order["estimated_hours"] = estimated_hours
        
        work_order["updated_at"] = "2025-10-01T00:00:00"
        work_orders[work_order_id] = work_order
        
        return json.dumps(work_order)

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "update_work_order",
                "description": "Update a work order's status, hours, or notes",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "work_order_id": {"type": "string", "description": "Work order ID"},
                        "status": {"type": "string", "description": "New status (assigned, in_progress, completed, cancelled)"},
                        "actual_hours": {"type": "number", "description": "Actual hours worked"},
                        "estimated_hours": {"type": "number", "description": "Estimated hours"},
                        "assigned_to": {"type": "string", "description": "New assigned user ID"},
                        "priority": {"type": "string", "description": "New priority (urgent, high, normal, low)"}
                    },
                    "required": ["work_order_id"]
                }
            }
        }
