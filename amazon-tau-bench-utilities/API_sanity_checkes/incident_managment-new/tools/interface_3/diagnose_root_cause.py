import json
from typing import Any, Dict, Optional
from tau_bench.envs.tool import Tool

class DiagnoseRootCause(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any], incident_id: str, conducted_by: str,
               analysis_method: str, timeline_start: str, timeline_end: Optional[str] = None,
               problem_id: Optional[str] = None, root_cause: Optional[str] = None,
               contributing_factors: Optional[str] = None, recommendations: Optional[str] = None,
               status: str = "in_progress") -> str:
        
        def generate_id(table: Dict[str, Any]) -> str:
            if not table:
                return "1"
            return str(max(int(k) for k in table.keys()) + 1)
        
        rcas = data.get("root_cause_analyses", {})
        incidents = data.get("incidents", {})
        users = data.get("users", {})
        problem_tickets = data.get("problem_tickets", {})
        
        # Validate incident exists
        if incident_id not in incidents:
            return json.dumps({"error": f"Incident {incident_id} not found"})
        
        # Validate conducting user exists
        if conducted_by not in users:
            return json.dumps({"error": f"Conducting user {conducted_by} not found"})
        
        # Validate problem if provided
        if problem_id and problem_id not in problem_tickets:
            return json.dumps({"error": f"Problem {problem_id} not found"})
        
        # Validate analysis_method
        valid_methods = ["five_whys", "fishbone", "fault_tree", "timeline_analysis", "failure_mode_analysis"]
        if analysis_method not in valid_methods:
            return json.dumps({"error": f"Invalid analysis_method. Must be one of {valid_methods}"})
        
        # Validate status
        valid_statuses = ["in_progress", "completed", "reviewed"]
        if status not in valid_statuses:
            return json.dumps({"error": f"Invalid status. Must be one of {valid_statuses}"})
        
        rca_id = generate_id(rcas)
        timestamp = "2025-10-01T00:00:00"
        
        new_rca = {
            "rca_id": rca_id,
            "incident_id": incident_id,
            "problem_id": problem_id,
            "conducted_by": conducted_by,
            "analysis_method": analysis_method,
            "timeline_start": timeline_start,
            "timeline_end": timeline_end,
            "root_cause": root_cause,
            "contributing_factors": contributing_factors,
            "recommendations": recommendations,
            "status": status,
            "created_at": timestamp,
            "updated_at": timestamp
        }
        
        rcas[rca_id] = new_rca
        return json.dumps(new_rca)

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "diagnose_root_cause",
                "description": "Record root cause analysis details",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "incident_id": {"type": "string", "description": "Incident ID"},
                        "conducted_by": {"type": "string", "description": "User ID conducting the analysis"},
                        "analysis_method": {"type": "string", "description": "Analysis method (five_whys, fishbone, fault_tree, timeline_analysis, failure_mode_analysis)"},
                        "timeline_start": {"type": "string", "description": "Timeline start timestamp"},
                        "timeline_end": {"type": "string", "description": "Timeline end timestamp"},
                        "problem_id": {"type": "string", "description": "Related problem ID"},
                        "root_cause": {"type": "string", "description": "Identified root cause"},
                        "contributing_factors": {"type": "string", "description": "Contributing factors"},
                        "recommendations": {"type": "string", "description": "Recommendations"},
                        "status": {"type": "string", "description": "Analysis status (in_progress, completed, reviewed), defaults to in_progress"}
                    },
                    "required": ["incident_id", "conducted_by", "analysis_method", "timeline_start"]
                }
            }
        }
