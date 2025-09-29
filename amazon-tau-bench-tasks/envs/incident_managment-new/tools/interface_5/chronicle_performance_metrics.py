import json
from typing import Any, Dict, Optional
from tau_bench.envs.tool import Tool

class ChroniclePerformanceMetrics(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any], incident_id: str, metric_type: str,
               actual_value: float, unit: str, sla_met: bool, calculated_by: str,
               target_value: Optional[float] = None) -> str:
        
        def generate_id(table: Dict[str, Any]) -> str:
            if not table:
                return "1"
            return str(max(int(k) for k in table.keys()) + 1)
        
        metrics = data.get("performance_metrics", {})
        incidents = data.get("incidents", {})
        users = data.get("users", {})
        
        # Validate incident exists
        if incident_id not in incidents:
            return json.dumps({"error": f"Incident {incident_id} not found"})
        
        # Validate calculating user exists
        if calculated_by not in users:
            return json.dumps({"error": f"Calculating user {calculated_by} not found"})
        
        # Validate metric_type
        valid_metric_types = ["response_time", "resolution_time", "escalation_count", "customer_impact_duration"]
        if metric_type not in valid_metric_types:
            return json.dumps({"error": f"Invalid metric_type. Must be one of {valid_metric_types}"})
        
        # Validate unit
        valid_units = ["minutes", "hours", "days", "count", "percentage"]
        if unit not in valid_units:
            return json.dumps({"error": f"Invalid unit. Must be one of {valid_units}"})
        
        metric_id = generate_id(metrics)
        timestamp = "2025-10-01T00:00:00"
        
        new_metric = {
            "metric_id": metric_id,
            "incident_id": incident_id,
            "metric_type": metric_type,
            "actual_value": actual_value,
            "target_value": target_value,
            "unit": unit,
            "sla_met": sla_met,
            "calculated_by": calculated_by,
            "created_at": timestamp
        }
        
        metrics[metric_id] = new_metric
        return json.dumps(new_metric)

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "chronicle_performance_metrics",
                "description": "Record a performance metric",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "incident_id": {"type": "string", "description": "Incident ID"},
                        "metric_type": {"type": "string", "description": "Metric type (response_time, resolution_time, escalation_count, customer_impact_duration)"},
                        "actual_value": {"type": "number", "description": "Actual metric value"},
                        "unit": {"type": "string", "description": "Unit of measurement (minutes, hours, days, count, percentage)"},
                        "sla_met": {"type": "boolean", "description": "Whether SLA was met (True/False)"},
                        "calculated_by": {"type": "string", "description": "User ID who recorded the metric"},
                        "target_value": {"type": "number", "description": "Target metric value"}
                    },
                    "required": ["incident_id", "metric_type", "actual_value", "unit", "sla_met", "calculated_by"]
                }
            }
        }
