import json
from typing import Any, Dict, Optional
from tau_bench.envs.tool import Tool

class RetrieveProblemTicket(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any], problem_id: Optional[str] = None,
               incident_id: Optional[str] = None, status: Optional[str] = None,
               priority: Optional[str] = None, assigned_to: Optional[str] = None,
               problem_type: Optional[str] = None) -> str:
        
        problem_tickets = data.get("problem_tickets", {})
        results = []
        
        for problem in problem_tickets.values():
            if problem_id and problem.get("problem_id") != problem_id:
                continue
            if incident_id and problem.get("incident_id") != incident_id:
                continue
            if status and problem.get("status") != status:
                continue
            if priority and problem.get("priority") != priority:
                continue
            if assigned_to and problem.get("assigned_to") != assigned_to:
                continue
            if problem_type and problem.get("problem_type") != problem_type:
                continue
            results.append(problem)
        
        return json.dumps(results)

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "retrieve_problem_ticket",
                "description": "Retrieve problem tickets by filters",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "problem_id": {"type": "string", "description": "Filter by problem ID"},
                        "incident_id": {"type": "string", "description": "Filter by related incident ID"},
                        "status": {"type": "string", "description": "Filter by status (new, investigating, identified, resolved, closed)"},
                        "priority": {"type": "string", "description": "Filter by priority (critical, high, medium, low)"},
                        "assigned_to": {"type": "string", "description": "Filter by assigned user ID"},
                        "problem_type": {"type": "string", "description": "Filter by problem type (hardware_failure, software_bug, configuration_error, capacity_issue, security_vulnerability, network_issue)"}
                    },
                    "required": []
                }
            }
        }
