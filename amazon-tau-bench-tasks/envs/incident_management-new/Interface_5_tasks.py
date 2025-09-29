"""
Interface 5 Tasks - Incident Management Domain

This module contains example tasks for testing the functionality of Interface 5
in the incident management domain. These tasks demonstrate the launch/lookup/supervise
operations for managing incidents, changes, problems, and related entities.
"""

# Example Tasks for Interface 5

# Task 1: Launch a new client
LAUNCH_CLIENT_TASK = {
    "task_id": "task_001",
    "description": "Launch a new client for a manufacturing company",
    "function": "launch_client",
    "parameters": {
        "name": "ManufacturingPro Inc",
        "registration_number": "MF-2024-005",
        "client_type": "enterprise",
        "contact_email": "support@manufacturingpro.com",
        "contact_phone": "+1-555-0456",
        "address": "654 Industrial Park, Detroit, MI 48201",
        "country": "United States",
        "timezone": "America/Detroit",
        "status": "active"
    },
    "expected_result": "Client launched successfully with unique client_id"
}

# Task 2: Launch a user account
LAUNCH_USER_TASK = {
    "task_id": "task_002",
    "description": "Launch a user account for the production manager",
    "function": "launch_user_account",
    "parameters": {
        "first_name": "David",
        "last_name": "Thompson",
        "email": "david.thompson@manufacturingpro.com",
        "role": "production_manager",
        "timezone": "America/Detroit",
        "department": "Production",
        "client_id": "5",  # Assuming client_id from previous task
        "status": "active"
    },
    "expected_result": "User account launched successfully with unique user_id"
}

# Task 3: Launch a product
LAUNCH_PRODUCT_TASK = {
    "task_id": "task_003",
    "description": "Launch a new product for quality control system",
    "function": "launch_product",
    "parameters": {
        "name": "Quality Control System",
        "product_type": "software",
        "version": "1.8.4",
        "vendor_id": "5",  # Assuming vendor exists
        "description": "Advanced quality control and inspection system",
        "status": "active"
    },
    "expected_result": "Product launched successfully with unique product_id"
}

# Task 4: Launch a client subscription
LAUNCH_SUBSCRIPTION_TASK = {
    "task_id": "task_004",
    "description": "Launch a subscription for the client to the quality control system",
    "function": "launch_client_subscription",
    "parameters": {
        "client_id": "5",
        "product_id": "5",
        "subscription_type": "enterprise",
        "service_level_tier": "platinum",
        "start_date": "2024-05-01T00:00:00Z",
        "end_date": "2025-04-30T23:59:59Z",
        "renewal_date": "2025-04-01T00:00:00Z",
        "status": "active"
    },
    "expected_result": "Subscription launched successfully with unique subscription_id"
}

# Task 5: Launch an incident
LAUNCH_INCIDENT_TASK = {
    "task_id": "task_005",
    "description": "Launch a medium severity incident for quality control system issues",
    "function": "launch_incident",
    "parameters": {
        "title": "Quality Control System Calibration Issues - Medium",
        "description": "Quality control system showing inaccurate measurements",
        "category": "hardware",
        "severity": "medium",
        "impact": "medium",
        "reporter_id": "5",
        "client_id": "5",
        "detection_timestamp": "2024-05-12T10:15:00Z",
        "assigned_to": "5",
        "component_id": "5",
        "status": "open"
    },
    "expected_result": "Incident launched successfully with unique incident_id"
}

# Task 6: Lookup incident details
LOOKUP_INCIDENT_TASK = {
    "task_id": "task_006",
    "description": "Lookup details of the created incident",
    "function": "lookup_incident",
    "parameters": {
        "incident_id": "5"
    },
    "expected_result": "Incident details returned with all relevant information"
}

# Task 7: Tweak incident status
TWEAK_INCIDENT_STATUS_TASK = {
    "task_id": "task_007",
    "description": "Tweak incident status to investigating",
    "function": "tweak_incident_status",
    "parameters": {
        "incident_id": "5",
        "status": "investigating",
        "assigned_to": "5",
        "severity": "medium",
        "impact": "medium"
    },
    "expected_result": "Incident status tweaked successfully"
}

# Task 8: Launch a change request
LAUNCH_CHANGE_REQUEST_TASK = {
    "task_id": "task_008",
    "description": "Launch a change request to recalibrate quality control system",
    "function": "launch_change_request",
    "parameters": {
        "title": "Quality Control System Recalibration",
        "change_type": "normal",
        "risk_level": "medium",
        "description": "Recalibrate quality control sensors and update measurement algorithms",
        "justification": "Ensure accurate quality measurements and compliance",
        "requester_id": "5",
        "approver_id": "5",
        "incident_id": "5",
        "scheduled_start": "2024-05-15T06:00:00Z",
        "scheduled_end": "2024-05-15T08:00:00Z",
        "status": "approved"
    },
    "expected_result": "Change request launched successfully with unique change_id"
}

# Task 9: Launch a work order
LAUNCH_WORK_ORDER_TASK = {
    "task_id": "task_009",
    "description": "Launch a work order for the quality control recalibration",
    "function": "launch_work_order",
    "parameters": {
        "title": "Quality Control System Recalibration",
        "work_type": "maintenance",
        "priority": "medium",
        "description": "Recalibrate quality control sensors and update algorithms",
        "assigned_to": "5",
        "incident_id": "5",
        "change_id": "5",
        "component_id": "5",
        "estimated_hours": 4.0,
        "status": "assigned"
    },
    "expected_result": "Work order launched successfully with unique work_order_id"
}

# Task 10: Chronicle communication
CHRONICLE_COMMUNICATION_TASK = {
    "task_id": "task_010",
    "description": "Chronicle communication about the incident",
    "function": "chronicle_communication",
    "parameters": {
        "incident_id": "5",
        "sender_id": "5",
        "recipient_type": "client",
        "communication_type": "status_update",
        "delivery_method": "email",
        "message_summary": "Investigating quality control system calibration issues",
        "recipient_id": "5",
        "delivery_status": "sent",
        "sent_timestamp": "2024-05-12T10:30:00Z"
    },
    "expected_result": "Communication chronicled successfully"
}

# Task 11: Execute workaround
EXECUTE_WORKAROUND_TASK = {
    "task_id": "task_011",
    "description": "Execute a temporary workaround for quality control issues",
    "function": "execute_workaround",
    "parameters": {
        "incident_id": "5",
        "description": "Use manual calibration procedures and backup measurement tools",
        "effectiveness": "high",
        "implementing_user": "5",
        "implementation_timestamp": "2024-05-12T11:00:00Z",
        "status": "executed"
    },
    "expected_result": "Workaround executed successfully"
}

# Task 12: Supervise incident escalation
SUPERVISE_ESCALATION_TASK = {
    "task_id": "task_012",
    "description": "Supervise escalation of the incident to quality assurance team",
    "function": "supervise_incident_escalation",
    "parameters": {
        "incident_id": "5",
        "escalated_to": "6",  # Assuming QA specialist user_id
        "escalated_by": "5",
        "escalation_level": "technical",
        "reason": "Requires quality assurance expertise for calibration",
        "escalation_timestamp": "2024-05-12T10:45:00Z",
        "acknowledged_timestamp": "2024-05-12T11:00:00Z",
        "status": "acknowledged"
    },
    "expected_result": "Incident escalation supervised successfully"
}

# Task 13: Finalize incident
FINALIZE_INCIDENT_TASK = {
    "task_id": "task_013",
    "description": "Finalize the quality control incident",
    "function": "finalize_incident",
    "parameters": {
        "incident_id": "5",
        "resolution_summary": "Recalibrated quality control system and resolved measurement issues",
        "resolution_timestamp": "2024-05-15T09:00:00Z",
        "root_cause": "Sensor drift and outdated calibration parameters",
        "actions_taken": "Recalibrated sensors, updated algorithms, verified accuracy",
        "affected_clients": "5",
        "communications_sent": "5",
        "closure_timestamp": "2024-05-15T09:15:00Z"
    },
    "expected_result": "Incident finalized successfully"
}

# Task 14: Form incident report
FORM_REPORT_TASK = {
    "task_id": "task_014",
    "description": "Form a post-incident report",
    "function": "form_incident_report",
    "parameters": {
        "incident_id": "5",
        "report_type": "post_incident",
        "generated_by": "5",
        "report_period_start": "2024-05-12T10:15:00Z",
        "report_period_end": "2024-05-15T09:15:00Z",
        "status": "completed"
    },
    "expected_result": "Incident report formed successfully"
}

# Task 15: Book post-incident review
BOOK_REVIEW_TASK = {
    "task_id": "task_015",
    "description": "Book a post-incident review meeting",
    "function": "book_post_incident_review",
    "parameters": {
        "incident_id": "5",
        "facilitator_id": "5",
        "scheduled_date": "2024-05-16T14:00:00Z",
        "actual_date": "2024-05-16T14:00:00Z",
        "attendees": "5,6,7",  # User IDs of attendees
        "what_went_well": "Effective escalation and calibration process",
        "what_could_improve": "Better monitoring and proactive calibration",
        "action_items": "Implement calibration monitoring, schedule regular maintenance",
        "lessons_learned": "Need proactive quality control system monitoring",
        "status": "completed"
    },
    "expected_result": "Post-incident review booked successfully"
}

# All tasks for Interface 5
INTERFACE_5_TASKS = [
    LAUNCH_CLIENT_TASK,
    LAUNCH_USER_TASK,
    LAUNCH_PRODUCT_TASK,
    LAUNCH_SUBSCRIPTION_TASK,
    LAUNCH_INCIDENT_TASK,
    LOOKUP_INCIDENT_TASK,
    TWEAK_INCIDENT_STATUS_TASK,
    LAUNCH_CHANGE_REQUEST_TASK,
    LAUNCH_WORK_ORDER_TASK,
    CHRONICLE_COMMUNICATION_TASK,
    EXECUTE_WORKAROUND_TASK,
    SUPERVISE_ESCALATION_TASK,
    FINALIZE_INCIDENT_TASK,
    FORM_REPORT_TASK,
    BOOK_REVIEW_TASK
]

def get_task_by_id(task_id):
    """Get a specific task by its ID"""
    for task in INTERFACE_5_TASKS:
        if task["task_id"] == task_id:
            return task
    return None

def get_tasks_by_function(function_name):
    """Get all tasks for a specific function"""
    return [task for task in INTERFACE_5_TASKS if task["function"] == function_name]

def get_all_tasks():
    """Get all tasks for Interface 5"""
    return INTERFACE_5_TASKS

def get_task_count():
    """Get the total number of tasks"""
    return len(INTERFACE_5_TASKS)
