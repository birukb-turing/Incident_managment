import json
from typing import Any, Dict, Optional
from tau_bench.envs.tool import Tool

class SchedulePostIncidentReview(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any], incident_id: str, facilitator_id: str,
               scheduled_date: str, actual_date: Optional[str] = None,
               attendees: Optional[str] = None, what_went_well: Optional[str] = None,
               what_could_improve: Optional[str] = None, action_items: Optional[str] = None,
               lessons_learned: Optional[str] = None, status: str = "scheduled") -> str:
        
        def generate_id(table: Dict[str, Any]) -> str:
            if not table:
                return "1"
            return str(max(int(k) for k in table.keys()) + 1)
        
        reviews = data.get("post_incident_reviews", {})
        incidents = data.get("incidents", {})
        users = data.get("users", {})
        
        # Validate incident exists
        if incident_id not in incidents:
            return json.dumps({"error": f"Incident {incident_id} not found"})
        
        # Validate facilitator exists
        if facilitator_id not in users:
            return json.dumps({"error": f"Facilitator {facilitator_id} not found"})
        
        # Validate status
        valid_statuses = ["scheduled", "completed", "action_items_pending", "closed"]
        if status not in valid_statuses:
            return json.dumps({"error": f"Invalid status. Must be one of {valid_statuses}"})
        
        review_id = generate_id(reviews)
        timestamp = "2025-10-01T00:00:00"
        
        new_review = {
            "review_id": review_id,
            "incident_id": incident_id,
            "facilitator_id": facilitator_id,
            "scheduled_date": scheduled_date,
            "actual_date": actual_date,
            "attendees": attendees,
            "what_went_well": what_went_well,
            "what_could_improve": what_could_improve,
            "action_items": action_items,
            "lessons_learned": lessons_learned,
            "status": status,
            "created_at": timestamp,
            "updated_at": timestamp
        }
        
        reviews[review_id] = new_review
        return json.dumps(new_review)

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "schedule_post_incident_review",
                "description": "Schedule or record a post-incident review",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "incident_id": {"type": "string", "description": "Incident ID"},
                        "facilitator_id": {"type": "string", "description": "Facilitator user ID"},
                        "scheduled_date": {"type": "string", "description": "Scheduled review date"},
                        "actual_date": {"type": "string", "description": "Actual review date"},
                        "attendees": {"type": "string", "description": "List of attendees"},
                        "what_went_well": {"type": "string", "description": "What went well summary"},
                        "what_could_improve": {"type": "string", "description": "What could improve summary"},
                        "action_items": {"type": "string", "description": "Action items from review"},
                        "lessons_learned": {"type": "string", "description": "Lessons learned"},
                        "status": {"type": "string", "description": "Review status (scheduled, completed, action_items_pending, closed), defaults to scheduled"}
                    },
                    "required": ["incident_id", "facilitator_id", "scheduled_date"]
                }
            }
        }
