"""
Interface 3 Tasks - Incident Management Domain

This module contains example tasks for testing the functionality of Interface 3
in the incident management domain. These tasks demonstrate the add/retrieve/handle
operations for managing incidents, changes, problems, and related entities.
"""

# Example Tasks for Interface 3

# Task 1: Add a new client
ADD_CLIENT_TASK = {
    "task_id": "task_001",
    "description": "Add a new client for an e-commerce platform",
    "function": "add_client",
    "parameters": {
        "name": "ShopTech Global",
        "registration_number": "EC-2024-003",
        "client_type": "enterprise",
        "contact_email": "support@shoptechglobal.com",
        "contact_phone": "+1-555-0789",
        "address": "789 Commerce Street, San Francisco, CA 94105",
        "country": "United States",
        "timezone": "America/Los_Angeles",
        "status": "active"
    },
    "expected_result": "Client added successfully with unique client_id"
}

# Task 2: Add a user account
ADD_USER_TASK = {
    "task_id": "task_002",
    "description": "Add a user account for the technical lead",
    "function": "add_user_account",
    "parameters": {
        "first_name": "Michael",
        "last_name": "Chen",
        "email": "michael.chen@shoptechglobal.com",
        "role": "technical_lead",
        "timezone": "America/Los_Angeles",
        "department": "Engineering",
        "client_id": "3",  # Assuming client_id from previous task
        "status": "active"
    },
    "expected_result": "User account added successfully with unique user_id"
}

# Task 3: Add a product
ADD_PRODUCT_TASK = {
    "task_id": "task_003",
    "description": "Add a new product for payment processing",
    "function": "add_product",
    "parameters": {
        "name": "Secure Payment Gateway",
        "product_type": "software",
        "version": "4.0.2",
        "vendor_id": "3",  # Assuming vendor exists
        "description": "Secure and reliable payment processing solution",
        "status": "active"
    },
    "expected_result": "Product added successfully with unique product_id"
}

# Task 4: Add a client subscription
ADD_SUBSCRIPTION_TASK = {
    "task_id": "task_004",
    "description": "Add a subscription for the client to the payment gateway",
    "function": "add_client_subscription",
    "parameters": {
        "client_id": "3",
        "product_id": "3",
        "subscription_type": "premium",
        "service_level_tier": "diamond",
        "start_date": "2024-03-01T00:00:00Z",
        "end_date": "2025-02-28T23:59:59Z",
        "renewal_date": "2025-02-01T00:00:00Z",
        "status": "active"
    },
    "expected_result": "Subscription added successfully with unique subscription_id"
}

# Task 5: Add an incident
ADD_INCIDENT_TASK = {
    "task_id": "task_005",
    "description": "Add a medium severity incident for payment processing issues",
    "function": "add_incident",
    "parameters": {
        "title": "Payment Processing Delays - Medium",
        "description": "Payment transactions experiencing 30-second delays",
        "category": "performance",
        "severity": "medium",
        "impact": "medium",
        "reporter_id": "3",
        "client_id": "3",
        "detection_timestamp": "2024-03-05T14:20:00Z",
        "assigned_to": "3",
        "component_id": "3",
        "status": "open"
    },
    "expected_result": "Incident added successfully with unique incident_id"
}

# Task 6: Retrieve incident details
RETRIEVE_INCIDENT_TASK = {
    "task_id": "task_006",
    "description": "Retrieve details of the created incident",
    "function": "retrieve_incident",
    "parameters": {
        "incident_id": "3"
    },
    "expected_result": "Incident details returned with all relevant information"
}

# Task 7: Modify incident status
MODIFY_INCIDENT_STATUS_TASK = {
    "task_id": "task_007",
    "description": "Modify incident status to investigating",
    "function": "modify_incident_status",
    "parameters": {
        "incident_id": "3",
        "status": "investigating",
        "assigned_to": "3",
        "severity": "medium",
        "impact": "medium"
    },
    "expected_result": "Incident status modified successfully"
}

# Task 8: Add a change request
ADD_CHANGE_REQUEST_TASK = {
    "task_id": "task_008",
    "description": "Add a change request to optimize payment processing",
    "function": "add_change_request",
    "parameters": {
        "title": "Payment Processing Performance Optimization",
        "change_type": "normal",
        "risk_level": "low",
        "description": "Optimize payment processing algorithms to reduce delays",
        "justification": "Improve customer experience and reduce transaction times",
        "requester_id": "3",
        "approver_id": "3",
        "incident_id": "3",
        "scheduled_start": "2024-03-08T01:00:00Z",
        "scheduled_end": "2024-03-08T03:00:00Z",
        "status": "approved"
    },
    "expected_result": "Change request added successfully with unique change_id"
}

# Task 9: Add a work order
ADD_WORK_ORDER_TASK = {
    "task_id": "task_009",
    "description": "Add a work order for the performance optimization",
    "function": "add_work_order",
    "parameters": {
        "title": "Payment Processing Performance Optimization",
        "work_type": "optimization",
        "priority": "medium",
        "description": "Optimize payment processing algorithms and database queries",
        "assigned_to": "3",
        "incident_id": "3",
        "change_id": "3",
        "component_id": "3",
        "estimated_hours": 6.0,
        "status": "assigned"
    },
    "expected_result": "Work order added successfully with unique work_order_id"
}

# Task 10: Capture communication
CAPTURE_COMMUNICATION_TASK = {
    "task_id": "task_010",
    "description": "Capture communication about the incident",
    "function": "capture_communication",
    "parameters": {
        "incident_id": "3",
        "sender_id": "3",
        "recipient_type": "client",
        "communication_type": "status_update",
        "delivery_method": "email",
        "message_summary": "Investigating payment processing delays",
        "recipient_id": "3",
        "delivery_status": "sent",
        "sent_timestamp": "2024-03-05T14:35:00Z"
    },
    "expected_result": "Communication captured successfully"
}

# Task 11: Deploy workaround
DEPLOY_WORKAROUND_TASK = {
    "task_id": "task_011",
    "description": "Deploy a temporary workaround for payment delays",
    "function": "deploy_workaround",
    "parameters": {
        "incident_id": "3",
        "description": "Increase payment processing timeout and add retry logic",
        "effectiveness": "high",
        "implementing_user": "3",
        "implementation_timestamp": "2024-03-05T15:00:00Z",
        "status": "deployed"
    },
    "expected_result": "Workaround deployed successfully"
}

# Task 12: Handle incident escalation
HANDLE_ESCALATION_TASK = {
    "task_id": "task_012",
    "description": "Handle escalation of the incident to performance team",
    "function": "handle_incident_escalation",
    "parameters": {
        "incident_id": "3",
        "escalated_to": "4",  # Assuming performance specialist user_id
        "escalated_by": "3",
        "escalation_level": "technical",
        "reason": "Requires performance optimization expertise",
        "escalation_timestamp": "2024-03-05T14:50:00Z",
        "acknowledged_timestamp": "2024-03-05T15:05:00Z",
        "status": "acknowledged"
    },
    "expected_result": "Incident escalation handled successfully"
}

# Task 13: Close incident
CLOSE_INCIDENT_TASK = {
    "task_id": "task_013",
    "description": "Close the payment processing incident",
    "function": "close_incident",
    "parameters": {
        "incident_id": "3",
        "resolution_summary": "Optimized payment processing algorithms and resolved delays",
        "resolution_timestamp": "2024-03-08T04:00:00Z",
        "root_cause": "Inefficient database queries causing processing delays",
        "actions_taken": "Optimized queries, increased connection pool, added caching",
        "affected_clients": "3",
        "communications_sent": "3",
        "closure_timestamp": "2024-03-08T04:15:00Z"
    },
    "expected_result": "Incident closed successfully"
}

# Task 14: Produce incident report
PRODUCE_REPORT_TASK = {
    "task_id": "task_014",
    "description": "Produce a post-incident report",
    "function": "produce_incident_report",
    "parameters": {
        "incident_id": "3",
        "report_type": "post_incident",
        "generated_by": "3",
        "report_period_start": "2024-03-05T14:20:00Z",
        "report_period_end": "2024-03-08T04:15:00Z",
        "status": "completed"
    },
    "expected_result": "Incident report produced successfully"
}

# Task 15: Plan post-incident review
PLAN_REVIEW_TASK = {
    "task_id": "task_015",
    "description": "Plan a post-incident review meeting",
    "function": "plan_post_incident_review",
    "parameters": {
        "incident_id": "3",
        "facilitator_id": "3",
        "scheduled_date": "2024-03-09T11:00:00Z",
        "actual_date": "2024-03-09T11:00:00Z",
        "attendees": "3,4,5",  # User IDs of attendees
        "what_went_well": "Quick workaround deployment and effective optimization",
        "what_could_improve": "Better performance monitoring and proactive optimization",
        "action_items": "Implement performance monitoring, schedule regular optimization",
        "lessons_learned": "Need continuous performance monitoring and optimization",
        "status": "completed"
    },
    "expected_result": "Post-incident review planned successfully"
}

# All tasks for Interface 3
INTERFACE_3_TASKS = [
    ADD_CLIENT_TASK,
    ADD_USER_TASK,
    ADD_PRODUCT_TASK,
    ADD_SUBSCRIPTION_TASK,
    ADD_INCIDENT_TASK,
    RETRIEVE_INCIDENT_TASK,
    MODIFY_INCIDENT_STATUS_TASK,
    ADD_CHANGE_REQUEST_TASK,
    ADD_WORK_ORDER_TASK,
    CAPTURE_COMMUNICATION_TASK,
    DEPLOY_WORKAROUND_TASK,
    HANDLE_ESCALATION_TASK,
    CLOSE_INCIDENT_TASK,
    PRODUCE_REPORT_TASK,
    PLAN_REVIEW_TASK
]

def get_task_by_id(task_id):
    """Get a specific task by its ID"""
    for task in INTERFACE_3_TASKS:
        if task["task_id"] == task_id:
            return task
    return None

def get_tasks_by_function(function_name):
    """Get all tasks for a specific function"""
    return [task for task in INTERFACE_3_TASKS if task["function"] == function_name]

def get_all_tasks():
    """Get all tasks for Interface 3"""
    return INTERFACE_3_TASKS

def get_task_count():
    """Get the total number of tasks"""
    return len(INTERFACE_3_TASKS)
