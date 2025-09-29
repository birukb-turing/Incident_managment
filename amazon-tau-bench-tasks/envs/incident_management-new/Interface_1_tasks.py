"""
Interface 1 Tasks - Incident Management Domain

This module contains example tasks for testing the functionality of Interface 1
in the incident management domain. These tasks demonstrate the basic operations
for creating, retrieving, and managing incidents, changes, problems, and related entities.
"""

# Example Tasks for Interface 1

# Task 1: Create a new client
CREATE_CLIENT_TASK = {
    "task_id": "task_001",
    "description": "Create a new client for a financial services company",
    "function": "create_client",
    "parameters": {
        "name": "Acme Financial Services",
        "registration_number": "FS-2024-001",
        "client_type": "enterprise",
        "contact_email": "it-support@acmefinancial.com",
        "contact_phone": "+1-555-0123",
        "address": "123 Financial District, New York, NY 10004",
        "country": "United States",
        "timezone": "America/New_York",
        "status": "active"
    },
    "expected_result": "Client created successfully with unique client_id"
}

# Task 2: Create a user account
CREATE_USER_TASK = {
    "task_id": "task_002",
    "description": "Create a user account for the IT support team lead",
    "function": "create_user_account",
    "parameters": {
        "first_name": "John",
        "last_name": "Smith",
        "email": "john.smith@acmefinancial.com",
        "role": "team_lead",
        "timezone": "America/New_York",
        "department": "IT Support",
        "client_id": "1",  # Assuming client_id from previous task
        "status": "active"
    },
    "expected_result": "User account created successfully with unique user_id"
}

# Task 3: Create a product
CREATE_PRODUCT_TASK = {
    "task_id": "task_003",
    "description": "Create a new product for email services",
    "function": "create_product",
    "parameters": {
        "name": "Enterprise Email Service",
        "product_type": "software",
        "version": "2.1.0",
        "vendor_id": "1",  # Assuming vendor exists
        "description": "Secure enterprise email solution with advanced features",
        "status": "active"
    },
    "expected_result": "Product created successfully with unique product_id"
}

# Task 4: Create a client subscription
CREATE_SUBSCRIPTION_TASK = {
    "task_id": "task_004",
    "description": "Create a subscription for the client to the email service",
    "function": "create_client_subscription",
    "parameters": {
        "client_id": "1",
        "product_id": "1",
        "subscription_type": "premium",
        "service_level_tier": "gold",
        "start_date": "2024-01-01T00:00:00Z",
        "end_date": "2024-12-31T23:59:59Z",
        "renewal_date": "2024-12-01T00:00:00Z",
        "status": "active"
    },
    "expected_result": "Subscription created successfully with unique subscription_id"
}

# Task 5: Create an incident
CREATE_INCIDENT_TASK = {
    "task_id": "task_005",
    "description": "Create a critical incident for email service outage",
    "function": "create_incident",
    "parameters": {
        "title": "Email Service Outage - Critical",
        "description": "Complete email service outage affecting all users",
        "category": "service_outage",
        "severity": "critical",
        "impact": "high",
        "reporter_id": "1",
        "client_id": "1",
        "detection_timestamp": "2024-01-15T09:30:00Z",
        "assigned_to": "1",
        "component_id": "1",
        "status": "open"
    },
    "expected_result": "Incident created successfully with unique incident_id"
}

# Task 6: Retrieve incident details
GET_INCIDENT_TASK = {
    "task_id": "task_006",
    "description": "Retrieve details of the created incident",
    "function": "get_incident",
    "parameters": {
        "incident_id": "1"
    },
    "expected_result": "Incident details returned with all relevant information"
}

# Task 7: Update incident status
UPDATE_INCIDENT_STATUS_TASK = {
    "task_id": "task_007",
    "description": "Update incident status to in_progress",
    "function": "update_incident_status",
    "parameters": {
        "incident_id": "1",
        "status": "in_progress",
        "assigned_to": "1",
        "severity": "critical",
        "impact": "high"
    },
    "expected_result": "Incident status updated successfully"
}

# Task 8: Create a change request
CREATE_CHANGE_REQUEST_TASK = {
    "task_id": "task_008",
    "description": "Create a change request to fix the email service",
    "function": "create_change_request",
    "parameters": {
        "title": "Emergency Email Service Fix",
        "change_type": "emergency",
        "risk_level": "high",
        "description": "Apply emergency patch to resolve email service outage",
        "justification": "Critical business impact - all email services down",
        "requester_id": "1",
        "approver_id": "1",
        "incident_id": "1",
        "scheduled_start": "2024-01-15T10:00:00Z",
        "scheduled_end": "2024-01-15T11:00:00Z",
        "status": "approved"
    },
    "expected_result": "Change request created successfully with unique change_id"
}

# Task 9: Create a work order
CREATE_WORK_ORDER_TASK = {
    "task_id": "task_009",
    "description": "Create a work order for the emergency fix",
    "function": "create_work_order",
    "parameters": {
        "title": "Apply Email Service Emergency Patch",
        "work_type": "maintenance",
        "priority": "critical",
        "description": "Apply emergency patch to restore email services",
        "assigned_to": "1",
        "incident_id": "1",
        "change_id": "1",
        "component_id": "1",
        "estimated_hours": 2.0,
        "status": "assigned"
    },
    "expected_result": "Work order created successfully with unique work_order_id"
}

# Task 10: Record communication
RECORD_COMMUNICATION_TASK = {
    "task_id": "task_010",
    "description": "Record communication about the incident",
    "function": "record_communication",
    "parameters": {
        "incident_id": "1",
        "sender_id": "1",
        "recipient_type": "client",
        "communication_type": "status_update",
        "delivery_method": "email",
        "message_summary": "Working on emergency fix for email service outage",
        "recipient_id": "1",
        "delivery_status": "sent",
        "sent_timestamp": "2024-01-15T09:45:00Z"
    },
    "expected_result": "Communication recorded successfully"
}

# Task 11: Implement workaround
IMPLEMENT_WORKAROUND_TASK = {
    "task_id": "task_011",
    "description": "Implement a temporary workaround for the email service",
    "function": "implement_workaround",
    "parameters": {
        "incident_id": "1",
        "description": "Redirect email traffic to backup servers",
        "effectiveness": "high",
        "implementing_user": "1",
        "implementation_timestamp": "2024-01-15T10:15:00Z",
        "status": "implemented"
    },
    "expected_result": "Workaround implemented successfully"
}

# Task 12: Manage incident escalation
MANAGE_ESCALATION_TASK = {
    "task_id": "task_012",
    "description": "Escalate the incident to senior management",
    "function": "manage_incident_escalation",
    "parameters": {
        "incident_id": "1",
        "escalated_to": "2",  # Assuming senior manager user_id
        "escalated_by": "1",
        "escalation_level": "management",
        "reason": "Critical business impact - requires immediate attention",
        "escalation_timestamp": "2024-01-15T09:35:00Z",
        "acknowledged_timestamp": "2024-01-15T09:40:00Z",
        "status": "acknowledged"
    },
    "expected_result": "Incident escalated successfully"
}

# Task 13: Resolve incident
RESOLVE_INCIDENT_TASK = {
    "task_id": "task_013",
    "description": "Resolve the email service incident",
    "function": "resolve_incident",
    "parameters": {
        "incident_id": "1",
        "resolution_summary": "Applied emergency patch and restored email services",
        "resolution_timestamp": "2024-01-15T11:30:00Z",
        "root_cause": "Software bug in email server configuration",
        "actions_taken": "Applied patch, restarted services, verified functionality",
        "affected_clients": "1",
        "communications_sent": "1",
        "closure_timestamp": "2024-01-15T11:45:00Z"
    },
    "expected_result": "Incident resolved successfully"
}

# Task 14: Generate incident report
GENERATE_REPORT_TASK = {
    "task_id": "task_014",
    "description": "Generate a post-incident report",
    "function": "generate_incident_report",
    "parameters": {
        "incident_id": "1",
        "report_type": "post_incident",
        "generated_by": "1",
        "report_period_start": "2024-01-15T09:30:00Z",
        "report_period_end": "2024-01-15T11:45:00Z",
        "status": "completed"
    },
    "expected_result": "Incident report generated successfully"
}

# Task 15: Post-incident review
POST_INCIDENT_REVIEW_TASK = {
    "task_id": "task_015",
    "description": "Schedule a post-incident review meeting",
    "function": "post_incident_review",
    "parameters": {
        "incident_id": "1",
        "facilitator_id": "1",
        "scheduled_date": "2024-01-16T14:00:00Z",
        "actual_date": "2024-01-16T14:00:00Z",
        "attendees": "1,2,3",  # User IDs of attendees
        "what_went_well": "Quick response time and effective workaround",
        "what_could_improve": "Better monitoring and early detection",
        "action_items": "Implement better monitoring, update procedures",
        "lessons_learned": "Need proactive monitoring for critical services",
        "status": "completed"
    },
    "expected_result": "Post-incident review completed successfully"
}

# All tasks for Interface 1
INTERFACE_1_TASKS = [
    CREATE_CLIENT_TASK,
    CREATE_USER_TASK,
    CREATE_PRODUCT_TASK,
    CREATE_SUBSCRIPTION_TASK,
    CREATE_INCIDENT_TASK,
    GET_INCIDENT_TASK,
    UPDATE_INCIDENT_STATUS_TASK,
    CREATE_CHANGE_REQUEST_TASK,
    CREATE_WORK_ORDER_TASK,
    RECORD_COMMUNICATION_TASK,
    IMPLEMENT_WORKAROUND_TASK,
    MANAGE_ESCALATION_TASK,
    RESOLVE_INCIDENT_TASK,
    GENERATE_REPORT_TASK,
    POST_INCIDENT_REVIEW_TASK
]

def get_task_by_id(task_id):
    """Get a specific task by its ID"""
    for task in INTERFACE_1_TASKS:
        if task["task_id"] == task_id:
            return task
    return None

def get_tasks_by_function(function_name):
    """Get all tasks for a specific function"""
    return [task for task in INTERFACE_1_TASKS if task["function"] == function_name]

def get_all_tasks():
    """Get all tasks for Interface 1"""
    return INTERFACE_1_TASKS

def get_task_count():
    """Get the total number of tasks"""
    return len(INTERFACE_1_TASKS)
