import json
from typing import Any, Dict, Optional
from tau_bench.envs.tool import Tool

class InitiateProblemTicket(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any], title: str, description: str, problem_type: str,
               priority: str, reporter_id: str, assigned_to: Optional[str] = None,
               incident_id: Optional[str] = None, component_id: Optional[str] = None,
               root_cause: Optional[str] = None, status: str = "new") -> str:
        
        def generate_id(table: Dict[str, Any]) -> str:
            if not table:
                return "1"
            return str(max(int(k) for k in table.keys()) + 1)
        
        problem_tickets = data.get("problem_tickets", {})
        users = data.get("users", {})
        incidents = data.get("incidents", {})
        components = data.get("infrastructure_components", {})
        
        # Validate problem_type
        valid_problem_types = ["hardware_failure", "software_bug", "configuration_error", 
                              "capacity_issue", "security_vulnerability", "network_issue"]
        if problem_type not in valid_problem_types:
            return json.dumps({"error": f"Invalid problem_type. Must be one of {valid_problem_types}"})
        
        # Validate priority
        valid_priorities = ["critical", "high", "medium", "low"]
        if priority not in valid_priorities:
            return json.dumps({"error": f"Invalid priority. Must be one of {valid_priorities}"})
        
        # Validate status
        valid_statuses = ["new", "investigating", "identified", "resolved", "closed"]
        if status not in valid_statuses:
            return json.dumps({"error": f"Invalid status. Must be one of {valid_statuses}"})
        
        # Validate reporter exists
        if reporter_id not in users:
            return json.dumps({"error": f"Reporter {reporter_id} not found"})
        
        # Validate assigned_to if provided
        if assigned_to and assigned_to not in users:
            return json.dumps({"error": f"Assigned user {assigned_to} not found"})
        
        # Validate incident if provided
        if incident_id and incident_id not in incidents:
            return json.dumps({"error": f"Incident {incident_id} not found"})
        
        # Validate component if provided
        if component_id and component_id not in components:
            return json.dumps({"error": f"Component {component_id} not found"})
        
        problem_id = generate_id(problem_tickets)
        timestamp = "2025-10-01T00:00:00"
        
        new_problem = {
            "problem_id": problem_id,
            "title": title,
            "description": description,
            "problem_type": problem_type,
            "priority": priority,
            "status": status,
            "reporter_id": reporter_id,
            "assigned_to": assigned_to,
            "incident_id": incident_id,
            "component_id": component_id,
            "root_cause": root_cause,
            "created_at": timestamp,
            "updated_at": timestamp
        }
        
        problem_tickets[problem_id] = new_problem
        return json.dumps(new_problem)

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "initiate_problem_ticket",
                "description": "Create a new problem ticket",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "title": {"type": "string", "description": "Problem title"},
                        "description": {"type": "string", "description": "Problem description"},
                        "problem_type": {"type": "string", "description": "Problem type (hardware_failure, software_bug, configuration_error, capacity_issue, security_vulnerability, network_issue)"},
                        "priority": {"type": "string", "description": "Priority level (critical, high, medium, low)"},
                        "reporter_id": {"type": "string", "description": "Reporter user ID"},
                        "assigned_to": {"type": "string", "description": "Assigned user ID"},
                        "incident_id": {"type": "string", "description": "Related incident ID"},
                        "component_id": {"type": "string", "description": "Affected component ID"},
                        "root_cause": {"type": "string", "description": "Root cause if known"},
                        "status": {"type": "string", "description": "Problem status (new, investigating, identified, resolved, closed), defaults to new"}
                    },
                    "required": ["title", "description", "problem_type", "priority", "reporter_id"]
                }
            }
        }
