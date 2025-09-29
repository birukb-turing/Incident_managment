import json
from typing import Any, Dict, Optional
from tau_bench.envs.tool import Tool

class RetrieveWorkOrder(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any], work_order_id: Optional[str] = None,
               assigned_to: Optional[str] = None, status: Optional[str] = None,
               work_type: Optional[str] = None, priority: Optional[str] = None,
               incident_id: Optional[str] = None, change_id: Optional[str] = None) -> str:
        
        work_orders = data.get("work_orders", {})
        results = []
        
        for work_order in work_orders.values():
            if work_order_id and work_order.get("work_order_id") != work_order_id:
                continue
            if assigned_to and work_order.get("assigned_to") != assigned_to:
                continue
            if status and work_order.get("status") != status:
                continue
            if work_type and work_order.get("work_type") != work_type:
                continue
            if priority and work_order.get("priority") != priority:
                continue
            if incident_id and work_order.get("incident_id") != incident_id:
                continue
            if change_id and work_order.get("change_id") != change_id:
                continue
            results.append(work_order)
        
        return json.dumps(results)

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "retrieve_work_order",
                "description": "Retrieve work orders by filters",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "work_order_id": {"type": "string", "description": "Filter by work order ID"},
                        "assigned_to": {"type": "string", "description": "Filter by assigned user ID"},
                        "status": {"type": "string", "description": "Filter by status (assigned, in_progress, completed, cancelled)"},
                        "work_type": {"type": "string", "description": "Filter by work type (installation, maintenance, repair, upgrade, configuration, inspection)"},
                        "priority": {"type": "string", "description": "Filter by priority (urgent, high, normal, low)"},
                        "incident_id": {"type": "string", "description": "Filter by related incident ID"},
                        "change_id": {"type": "string", "description": "Filter by related change ID"}
                    },
                    "required": []
                }
            }
        }
