import json
from typing import Any, Dict, Optional
from tau_bench.envs.tool import Tool

class InitiateIncident(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any], title: str, description: str, category: str,
               severity: str, impact: str, reporter_id: str, client_id: str,
               detection_timestamp: str, assigned_to: Optional[str] = None,
               component_id: Optional[str] = None, status: str = "new") -> str:
        
        def generate_id(table: Dict[str, Any]) -> str:
            if not table:
                return "1"
            return str(max(int(k) for k in table.keys()) + 1)
        
        incidents = data.get("incidents", {})
        users = data.get("users", {})
        clients = data.get("clients", {})
        components = data.get("infrastructure_components", {})
        
        # Validate category
        valid_categories = ["service_outage", "performance_degradation", "security_incident", 
                           "data_issue", "user_access", "system_error"]
        if category not in valid_categories:
            return json.dumps({"error": f"Invalid category. Must be one of {valid_categories}"})
        
        # Validate severity
        valid_severities = ["P1", "P2", "P3", "P4"]
        if severity not in valid_severities:
            return json.dumps({"error": f"Invalid severity. Must be one of {valid_severities}"})
        
        # Validate impact
        valid_impacts = ["critical", "high", "medium", "low"]
        if impact not in valid_impacts:
            return json.dumps({"error": f"Invalid impact. Must be one of {valid_impacts}"})
        
        # Validate status
        valid_statuses = ["new", "in_progress", "escalated", "resolved", "closed"]
        if status not in valid_statuses:
            return json.dumps({"error": f"Invalid status. Must be one of {valid_statuses}"})
        
        # Validate reporter exists
        if reporter_id not in users:
            return json.dumps({"error": f"Reporter {reporter_id} not found"})
        
        # Validate client exists
        if client_id not in clients:
            return json.dumps({"error": f"Client {client_id} not found"})
        
        # Validate assigned_to if provided
        if assigned_to and assigned_to not in users:
            return json.dumps({"error": f"Assigned user {assigned_to} not found"})
        
        # Validate component if provided
        if component_id and component_id not in components:
            return json.dumps({"error": f"Component {component_id} not found"})
        
        incident_id = generate_id(incidents)
        timestamp = "2025-10-01T00:00:00"
        
        new_incident = {
            "incident_id": incident_id,
            "title": title,
            "description": description,
            "category": category,
            "severity": severity,
            "impact": impact,
            "status": status,
            "reporter_id": reporter_id,
            "assigned_to": assigned_to,
            "client_id": client_id,
            "component_id": component_id,
            "detection_timestamp": detection_timestamp,
            "resolution_timestamp": None,
            "closure_timestamp": None,
            "created_at": timestamp,
            "updated_at": timestamp
        }
        
        incidents[incident_id] = new_incident
        return json.dumps(new_incident)

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "initiate_incident",
                "description": "Create a new incident record",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "title": {"type": "string", "description": "Incident title"},
                        "description": {"type": "string", "description": "Incident description"},
                        "category": {"type": "string", "description": "Incident category (service_outage, performance_degradation, security_incident, data_issue, user_access, system_error)"},
                        "severity": {"type": "string", "description": "Severity level (P1, P2, P3, P4)"},
                        "impact": {"type": "string", "description": "Impact level (critical, high, medium, low)"},
                        "reporter_id": {"type": "string", "description": "Reporter user ID"},
                        "client_id": {"type": "string", "description": "Affected client ID"},
                        "detection_timestamp": {"type": "string", "description": "Detection timestamp"},
                        "assigned_to": {"type": "string", "description": "Assigned user ID"},
                        "component_id": {"type": "string", "description": "Affected component ID"},
                        "status": {"type": "string", "description": "Incident status (new, in_progress, escalated, resolved, closed), defaults to new"}
                    },
                    "required": ["title", "description", "category", "severity", "impact", "reporter_id", "client_id", "detection_timestamp"]
                }
            }
        }
