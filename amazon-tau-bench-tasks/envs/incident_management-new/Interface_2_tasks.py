"""
Interface 2 Tasks - Incident Management Domain

This module contains example tasks for testing the functionality of Interface 2
in the incident management domain. These tasks demonstrate the build/fetch/administer
operations for managing incidents, changes, problems, and related entities.
"""

# Example Tasks for Interface 2

# Task 1: Build a new client
BUILD_CLIENT_TASK = {
    "task_id": "task_001",
    "description": "Build a new client for a healthcare organization",
    "function": "build_client",
    "parameters": {
        "name": "MedTech Solutions",
        "registration_number": "HT-2024-002",
        "client_type": "enterprise",
        "contact_email": "support@medtechsolutions.com",
        "contact_phone": "+1-555-0456",
        "address": "456 Healthcare Blvd, Boston, MA 02115",
        "country": "United States",
        "timezone": "America/New_York",
        "status": "active"
    },
    "expected_result": "Client built successfully with unique client_id"
}

# Task 2: Build a user account
BUILD_USER_TASK = {
    "task_id": "task_002",
    "description": "Build a user account for the system administrator",
    "function": "build_user_account",
    "parameters": {
        "first_name": "Sarah",
        "last_name": "Johnson",
        "email": "sarah.johnson@medtechsolutions.com",
        "role": "system_admin",
        "timezone": "America/New_York",
        "department": "IT Operations",
        "client_id": "2",  # Assuming client_id from previous task
        "status": "active"
    },
    "expected_result": "User account built successfully with unique user_id"
}

# Task 3: Build a product
BUILD_PRODUCT_TASK = {
    "task_id": "task_003",
    "description": "Build a new product for patient management system",
    "function": "build_product",
    "parameters": {
        "name": "Patient Management System",
        "product_type": "software",
        "version": "3.2.1",
        "vendor_id": "2",  # Assuming vendor exists
        "description": "Comprehensive patient management and healthcare workflow system",
        "status": "active"
    },
    "expected_result": "Product built successfully with unique product_id"
}

# Task 4: Build a client subscription
BUILD_SUBSCRIPTION_TASK = {
    "task_id": "task_004",
    "description": "Build a subscription for the client to the patient management system",
    "function": "build_client_subscription",
    "parameters": {
        "client_id": "2",
        "product_id": "2",
        "subscription_type": "enterprise",
        "service_level_tier": "platinum",
        "start_date": "2024-02-01T00:00:00Z",
        "end_date": "2025-01-31T23:59:59Z",
        "renewal_date": "2025-01-01T00:00:00Z",
        "status": "active"
    },
    "expected_result": "Subscription built successfully with unique subscription_id"
}

# Task 5: Build an incident
BUILD_INCIDENT_TASK = {
    "task_id": "task_005",
    "description": "Build a high severity incident for database connectivity issues",
    "function": "build_incident",
    "parameters": {
        "title": "Database Connectivity Issues - High",
        "description": "Intermittent database connectivity affecting patient data access",
        "category": "connectivity",
        "severity": "high",
        "impact": "medium",
        "reporter_id": "2",
        "client_id": "2",
        "detection_timestamp": "2024-02-10T08:15:00Z",
        "assigned_to": "2",
        "component_id": "2",
        "status": "open"
    },
    "expected_result": "Incident built successfully with unique incident_id"
}

# Task 6: Fetch incident details
FETCH_INCIDENT_TASK = {
    "task_id": "task_006",
    "description": "Fetch details of the created incident",
    "function": "fetch_incident",
    "parameters": {
        "incident_id": "2"
    },
    "expected_result": "Incident details returned with all relevant information"
}

# Task 7: Revise incident status
REVISE_INCIDENT_STATUS_TASK = {
    "task_id": "task_007",
    "description": "Revise incident status to investigating",
    "function": "revise_incident_status",
    "parameters": {
        "incident_id": "2",
        "status": "investigating",
        "assigned_to": "2",
        "severity": "high",
        "impact": "medium"
    },
    "expected_result": "Incident status revised successfully"
}

# Task 8: Build a change request
BUILD_CHANGE_REQUEST_TASK = {
    "task_id": "task_008",
    "description": "Build a change request to fix database connectivity",
    "function": "build_change_request",
    "parameters": {
        "title": "Database Connection Pool Optimization",
        "change_type": "standard",
        "risk_level": "medium",
        "description": "Optimize database connection pool settings to resolve connectivity issues",
        "justification": "Improve system reliability and performance",
        "requester_id": "2",
        "approver_id": "2",
        "incident_id": "2",
        "scheduled_start": "2024-02-12T02:00:00Z",
        "scheduled_end": "2024-02-12T04:00:00Z",
        "status": "approved"
    },
    "expected_result": "Change request built successfully with unique change_id"
}

# Task 9: Build a work order
BUILD_WORK_ORDER_TASK = {
    "task_id": "task_009",
    "description": "Build a work order for the database optimization",
    "function": "build_work_order",
    "parameters": {
        "title": "Database Connection Pool Optimization",
        "work_type": "maintenance",
        "priority": "high",
        "description": "Optimize database connection pool configuration",
        "assigned_to": "2",
        "incident_id": "2",
        "change_id": "2",
        "component_id": "2",
        "estimated_hours": 4.0,
        "status": "assigned"
    },
    "expected_result": "Work order built successfully with unique work_order_id"
}

# Task 10: Log communication
LOG_COMMUNICATION_TASK = {
    "task_id": "task_010",
    "description": "Log communication about the incident",
    "function": "log_communication",
    "parameters": {
        "incident_id": "2",
        "sender_id": "2",
        "recipient_type": "client",
        "communication_type": "status_update",
        "delivery_method": "email",
        "message_summary": "Investigating database connectivity issues",
        "recipient_id": "2",
        "delivery_status": "sent",
        "sent_timestamp": "2024-02-10T08:30:00Z"
    },
    "expected_result": "Communication logged successfully"
}

# Task 11: Apply workaround
APPLY_WORKAROUND_TASK = {
    "task_id": "task_011",
    "description": "Apply a temporary workaround for database connectivity",
    "function": "apply_workaround",
    "parameters": {
        "incident_id": "2",
        "description": "Restart database services and clear connection pool",
        "effectiveness": "medium",
        "implementing_user": "2",
        "implementation_timestamp": "2024-02-10T09:00:00Z",
        "status": "implemented"
    },
    "expected_result": "Workaround applied successfully"
}

# Task 12: Administer incident escalation
ADMINISTER_ESCALATION_TASK = {
    "task_id": "task_012",
    "description": "Administer escalation of the incident to database team",
    "function": "administer_incident_escalation",
    "parameters": {
        "incident_id": "2",
        "escalated_to": "3",  # Assuming database specialist user_id
        "escalated_by": "2",
        "escalation_level": "technical",
        "reason": "Requires database specialist expertise",
        "escalation_timestamp": "2024-02-10T08:45:00Z",
        "acknowledged_timestamp": "2024-02-10T09:00:00Z",
        "status": "acknowledged"
    },
    "expected_result": "Incident escalation administered successfully"
}

# Task 13: Settle incident
SETTLE_INCIDENT_TASK = {
    "task_id": "task_013",
    "description": "Settle the database connectivity incident",
    "function": "settle_incident",
    "parameters": {
        "incident_id": "2",
        "resolution_summary": "Optimized database connection pool and resolved connectivity issues",
        "resolution_timestamp": "2024-02-12T05:00:00Z",
        "root_cause": "Insufficient connection pool size causing timeouts",
        "actions_taken": "Increased pool size, optimized timeout settings, restarted services",
        "affected_clients": "2",
        "communications_sent": "2",
        "closure_timestamp": "2024-02-12T05:15:00Z"
    },
    "expected_result": "Incident settled successfully"
}

# Task 14: Construct incident report
CONSTRUCT_REPORT_TASK = {
    "task_id": "task_014",
    "description": "Construct a post-incident report",
    "function": "construct_incident_report",
    "parameters": {
        "incident_id": "2",
        "report_type": "post_incident",
        "generated_by": "2",
        "report_period_start": "2024-02-10T08:15:00Z",
        "report_period_end": "2024-02-12T05:15:00Z",
        "status": "completed"
    },
    "expected_result": "Incident report constructed successfully"
}

# Task 15: Schedule post-incident review
SCHEDULE_REVIEW_TASK = {
    "task_id": "task_015",
    "description": "Schedule a post-incident review meeting",
    "function": "schedule_post_incident_review",
    "parameters": {
        "incident_id": "2",
        "facilitator_id": "2",
        "scheduled_date": "2024-02-13T10:00:00Z",
        "actual_date": "2024-02-13T10:00:00Z",
        "attendees": "2,3,4",  # User IDs of attendees
        "what_went_well": "Effective escalation and technical resolution",
        "what_could_improve": "Better monitoring and proactive maintenance",
        "action_items": "Implement database monitoring, schedule regular maintenance",
        "lessons_learned": "Need proactive database health monitoring",
        "status": "completed"
    },
    "expected_result": "Post-incident review scheduled successfully"
}

# All tasks for Interface 2
INTERFACE_2_TASKS = [
    BUILD_CLIENT_TASK,
    BUILD_USER_TASK,
    BUILD_PRODUCT_TASK,
    BUILD_SUBSCRIPTION_TASK,
    BUILD_INCIDENT_TASK,
    FETCH_INCIDENT_TASK,
    REVISE_INCIDENT_STATUS_TASK,
    BUILD_CHANGE_REQUEST_TASK,
    BUILD_WORK_ORDER_TASK,
    LOG_COMMUNICATION_TASK,
    APPLY_WORKAROUND_TASK,
    ADMINISTER_ESCALATION_TASK,
    SETTLE_INCIDENT_TASK,
    CONSTRUCT_REPORT_TASK,
    SCHEDULE_REVIEW_TASK
]

def get_task_by_id(task_id):
    """Get a specific task by its ID"""
    for task in INTERFACE_2_TASKS:
        if task["task_id"] == task_id:
            return task
    return None

def get_tasks_by_function(function_name):
    """Get all tasks for a specific function"""
    return [task for task in INTERFACE_2_TASKS if task["function"] == function_name]

def get_all_tasks():
    """Get all tasks for Interface 2"""
    return INTERFACE_2_TASKS

def get_task_count():
    """Get the total number of tasks"""
    return len(INTERFACE_2_TASKS)
