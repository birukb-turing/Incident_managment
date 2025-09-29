import json
from typing import Any, Dict, Optional
from tau_bench.envs.tool import Tool

class InitiateKnowledgeBaseArticle(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any], title: str, content_type: str, category: str,
               content: str, created_by: str, incident_id: Optional[str] = None,
               problem_id: Optional[str] = None, reviewed_by: Optional[str] = None,
               tags: Optional[str] = None, status: str = "draft") -> str:
        
        def generate_id(table: Dict[str, Any]) -> str:
            if not table:
                return "1"
            return str(max(int(k) for k in table.keys()) + 1)
        
        articles = data.get("knowledge_base_articles", {})
        users = data.get("users", {})
        incidents = data.get("incidents", {})
        problem_tickets = data.get("problem_tickets", {})
        
        # Validate creating user exists
        if created_by not in users:
            return json.dumps({"error": f"Creating user {created_by} not found"})
        
        # Validate reviewer if provided
        if reviewed_by and reviewed_by not in users:
            return json.dumps({"error": f"Reviewing user {reviewed_by} not found"})
        
        # Validate incident if provided
        if incident_id and incident_id not in incidents:
            return json.dumps({"error": f"Incident {incident_id} not found"})
        
        # Validate problem if provided
        if problem_id and problem_id not in problem_tickets:
            return json.dumps({"error": f"Problem {problem_id} not found"})
        
        # Validate content_type
        valid_content_types = ["troubleshooting_guide", "best_practices", "lessons_learned", "procedure", "faq"]
        if content_type not in valid_content_types:
            return json.dumps({"error": f"Invalid content_type. Must be one of {valid_content_types}"})
        
        # Validate category
        valid_categories = ["incident_management", "problem_resolution", "change_management", "monitoring", "security"]
        if category not in valid_categories:
            return json.dumps({"error": f"Invalid category. Must be one of {valid_categories}"})
        
        # Validate status
        valid_statuses = ["draft", "published", "archived"]
        if status not in valid_statuses:
            return json.dumps({"error": f"Invalid status. Must be one of {valid_statuses}"})
        
        article_id = generate_id(articles)
        timestamp = "2025-10-01T00:00:00"
        
        new_article = {
            "article_id": article_id,
            "title": title,
            "content_type": content_type,
            "category": category,
            "incident_id": incident_id,
            "problem_id": problem_id,
            "created_by": created_by,
            "reviewed_by": reviewed_by,
            "content": content,
            "tags": tags,
            "status": status,
            "created_at": timestamp,
            "updated_at": timestamp
        }
        
        articles[article_id] = new_article
        return json.dumps(new_article)

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "initiate_knowledge_base_article",
                "description": "Create a knowledge base article",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "title": {"type": "string", "description": "Article title"},
                        "content_type": {"type": "string", "description": "Content type (troubleshooting_guide, best_practices, lessons_learned, procedure, faq)"},
                        "category": {"type": "string", "description": "Article category (incident_management, problem_resolution, change_management, monitoring, security)"},
                        "content": {"type": "string", "description": "Article content"},
                        "created_by": {"type": "string", "description": "User ID creating the article"},
                        "incident_id": {"type": "string", "description": "Related incident ID"},
                        "problem_id": {"type": "string", "description": "Related problem ID"},
                        "reviewed_by": {"type": "string", "description": "User ID of reviewer"},
                        "tags": {"type": "string", "description": "Article tags"},
                        "status": {"type": "string", "description": "Article status (draft, published, archived), defaults to draft"}
                    },
                    "required": ["title", "content_type", "category", "content", "created_by"]
                }
            }
        }
