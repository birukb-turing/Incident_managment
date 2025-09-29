"""
Interface 4 Tasks - Incident Management Domain

This module contains example tasks for testing the functionality of Interface 4
in the incident management domain. These tasks demonstrate the initiate/query/govern
operations for managing incidents, changes, problems, and related entities.
"""

# Example Tasks for Interface 4

# Task 1: Initiate a new client
INITIATE_CLIENT_TASK = {
    "task_id": "task_001",
    "description": "Initiate a new client for a logistics company",
    "function": "initiate_client",
    "parameters": {
        "name": "LogiFlow Solutions",
        "registration_number": "LG-2024-004",
        "client_type": "enterprise",
        "contact_email": "support@logiflowsolutions.com",
        "contact_phone": "+1-555-0123",
        "address": "321 Supply Chain Ave, Chicago, IL 60601",
        "country": "United States",
        "timezone": "America/Chicago",
        "status": "active"
    },
    "expected_result": "Client initiated successfully with unique client_id"
}

# Task 2: Initiate a user account
INITIATE_USER_TASK = {
    "task_id": "task_002",
    "description": "Initiate a user account for the operations manager",
    "function": "initiate_user_account",
    "parameters": {
        "first_name": "Emily",
        "last_name": "Rodriguez",
        "email": "emily.rodriguez@logiflowsolutions.com",
        "role": "operations_manager",
        "timezone": "America/Chicago",
        "department": "Operations",
        "client_id": "4",  # Assuming client_id from previous task
        "status": "active"
    },
    "expected_result": "User account initiated successfully with unique user_id"
}

# Task 3: Initiate a product
INITIATE_PRODUCT_TASK = {
    "task_id": "task_003",
    "description": "Initiate a new product for fleet management",
    "function": "initiate_product",
    "parameters": {
        "name": "Fleet Management System",
        "product_type": "software",
        "version": "2.5.3",
        "vendor_id": "4",  # Assuming vendor exists
        "description": "Comprehensive fleet tracking and management solution",
        "status": "active"
    },
    "expected_result": "Product initiated successfully with unique product_id"
}

# Task 4: Initiate a client subscription
INITIATE_SUBSCRIPTION_TASK = {
    "task_id": "task_004",
    "description": "Initiate a subscription for the client to the fleet management system",
    "function": "initiate_client_subscription",
    "parameters": {
        "client_id": "4",
        "product_id": "4",
        "subscription_type": "enterprise",
        "service_level_tier": "gold",
        "start_date": "2024-04-01T00:00:00Z",
        "end_date": "2025-03-31T23:59:59Z",
        "renewal_date": "2025-03-01T00:00:00Z",
        "status": "active"
    },
    "expected_result": "Subscription initiated successfully with unique subscription_id"
}

# Task 5: Initiate an incident
INITIATE_INCIDENT_TASK = {
    "task_id": "task_005",
    "description": "Initiate a low severity incident for GPS tracking issues",
    "function": "initiate_incident",
    "parameters": {
        "title": "GPS Tracking Intermittent - Low",
        "description": "GPS tracking showing intermittent location updates",
        "category": "connectivity",
        "severity": "low",
        "impact": "low",
        "reporter_id": "4",
        "client_id": "4",
        "detection_timestamp": "2024-04-08T16:30:00Z",
        "assigned_to": "4",
        "component_id": "4",
        "status": "open"
    },
    "expected_result": "Incident initiated successfully with unique incident_id"
}

# Task 6: Query incident details
QUERY_INCIDENT_TASK = {
    "task_id": "task_006",
    "description": "Query details of the created incident",
    "function": "query_incident",
    "parameters": {
        "incident_id": "4"
    },
    "expected_result": "Incident details returned with all relevant information"
}

# Task 7: Adjust incident status
ADJUST_INCIDENT_STATUS_TASK = {
    "task_id": "task_007",
    "description": "Adjust incident status to investigating",
    "function": "adjust_incident_status",
    "parameters": {
        "incident_id": "4",
        "status": "investigating",
        "assigned_to": "4",
        "severity": "low",
        "impact": "low"
    },
    "expected_result": "Incident status adjusted successfully"
}

# Task 8: Initiate a change request
INITIATE_CHANGE_REQUEST_TASK = {
    "task_id": "task_008",
    "description": "Initiate a change request to fix GPS tracking",
    "function": "initiate_change_request",
    "parameters": {
        "title": "GPS Tracking Stability Improvement",
        "change_type": "normal",
        "risk_level": "low",
        "description": "Update GPS tracking firmware to improve stability",
        "justification": "Improve fleet tracking reliability and accuracy",
        "requester_id": "4",
        "approver_id": "4",
        "incident_id": "4",
        "scheduled_start": "2024-04-12T02:00:00Z",
        "scheduled_end": "2024-04-12T04:00:00Z",
        "status": "approved"
    },
    "expected_result": "Change request initiated successfully with unique change_id"
}

# Task 9: Initiate a work order
INITIATE_WORK_ORDER_TASK = {
    "task_id": "task_009",
    "description": "Initiate a work order for the GPS tracking fix",
    "function": "initiate_work_order",
    "parameters": {
        "title": "GPS Tracking Firmware Update",
        "work_type": "maintenance",
        "priority": "low",
        "description": "Update GPS tracking firmware on all fleet vehicles",
        "assigned_to": "4",
        "incident_id": "4",
        "change_id": "4",
        "component_id": "4",
        "estimated_hours": 3.0,
        "status": "assigned"
    },
    "expected_result": "Work order initiated successfully with unique work_order_id"
}

# Task 10: Note communication
NOTE_COMMUNICATION_TASK = {
    "task_id": "task_010",
    "description": "Note communication about the incident",
    "function": "note_communication",
    "parameters": {
        "incident_id": "4",
        "sender_id": "4",
        "recipient_type": "client",
        "communication_type": "status_update",
        "delivery_method": "email",
        "message_summary": "Investigating GPS tracking intermittent issues",
        "recipient_id": "4",
        "delivery_status": "sent",
        "sent_timestamp": "2024-04-08T16:45:00Z"
    },
    "expected_result": "Communication noted successfully"
}

# Task 11: Roll out workaround
ROLL_OUT_WORKAROUND_TASK = {
    "task_id": "task_011",
    "description": "Roll out a temporary workaround for GPS tracking",
    "function": "roll_out_workaround",
    "parameters": {
        "incident_id": "4",
        "description": "Restart GPS tracking services and clear cache",
        "effectiveness": "medium",
        "implementing_user": "4",
        "implementation_timestamp": "2024-04-08T17:00:00Z",
        "status": "rolled_out"
    },
    "expected_result": "Workaround rolled out successfully"
}

# Task 12: Govern incident escalation
GOVERN_ESCALATION_TASK = {
    "task_id": "task_012",
    "description": "Govern escalation of the incident to technical team",
    "function": "govern_incident_escalation",
    "parameters": {
        "incident_id": "4",
        "escalated_to": "5",  # Assuming technical specialist user_id
        "escalated_by": "4",
        "escalation_level": "technical",
        "reason": "Requires technical expertise for GPS system",
        "escalation_timestamp": "2024-04-08T16:55:00Z",
        "acknowledged_timestamp": "2024-04-08T17:10:00Z",
        "status": "acknowledged"
    },
    "expected_result": "Incident escalation governed successfully"
}

# Task 13: Conclude incident
CONCLUDE_INCIDENT_TASK = {
    "task_id": "task_013",
    "description": "Conclude the GPS tracking incident",
    "function": "conclude_incident",
    "parameters": {
        "incident_id": "4",
        "resolution_summary": "Updated GPS tracking firmware and resolved intermittent issues",
        "resolution_timestamp": "2024-04-12T05:00:00Z",
        "root_cause": "Outdated GPS firmware causing intermittent connectivity",
        "actions_taken": "Updated firmware, restarted services, verified tracking",
        "affected_clients": "4",
        "communications_sent": "4",
        "closure_timestamp": "2024-04-12T05:15:00Z"
    },
    "expected_result": "Incident concluded successfully"
}

# Task 14: Compose incident report
COMPOSE_REPORT_TASK = {
    "task_id": "task_014",
    "description": "Compose a post-incident report",
    "function": "compose_incident_report",
    "parameters": {
        "incident_id": "4",
        "report_type": "post_incident",
        "generated_by": "4",
        "report_period_start": "2024-04-08T16:30:00Z",
        "report_period_end": "2024-04-12T05:15:00Z",
        "status": "completed"
    },
    "expected_result": "Incident report composed successfully"
}

# Task 15: Arrange post-incident review
ARRANGE_REVIEW_TASK = {
    "task_id": "task_015",
    "description": "Arrange a post-incident review meeting",
    "function": "arrange_post_incident_review",
    "parameters": {
        "incident_id": "4",
        "facilitator_id": "4",
        "scheduled_date": "2024-04-13T09:00:00Z",
        "actual_date": "2024-04-13T09:00:00Z",
        "attendees": "4,5,6",  # User IDs of attendees
        "what_went_well": "Effective escalation and firmware update process",
        "what_could_improve": "Better monitoring and proactive maintenance",
        "action_items": "Implement GPS monitoring, schedule regular updates",
        "lessons_learned": "Need proactive GPS system monitoring and maintenance",
        "status": "completed"
    },
    "expected_result": "Post-incident review arranged successfully"
}

# All tasks for Interface 4
INTERFACE_4_TASKS = [
    INITIATE_CLIENT_TASK,
    INITIATE_USER_TASK,
    INITIATE_PRODUCT_TASK,
    INITIATE_SUBSCRIPTION_TASK,
    INITIATE_INCIDENT_TASK,
    QUERY_INCIDENT_TASK,
    ADJUST_INCIDENT_STATUS_TASK,
    INITIATE_CHANGE_REQUEST_TASK,
    INITIATE_WORK_ORDER_TASK,
    NOTE_COMMUNICATION_TASK,
    ROLL_OUT_WORKAROUND_TASK,
    GOVERN_ESCALATION_TASK,
    CONCLUDE_INCIDENT_TASK,
    COMPOSE_REPORT_TASK,
    ARRANGE_REVIEW_TASK
]

def get_task_by_id(task_id):
    """Get a specific task by its ID"""
    for task in INTERFACE_4_TASKS:
        if task["task_id"] == task_id:
            return task
    return None

def get_tasks_by_function(function_name):
    """Get all tasks for a specific function"""
    return [task for task in INTERFACE_4_TASKS if task["function"] == function_name]

def get_all_tasks():
    """Get all tasks for Interface 4"""
    return INTERFACE_4_TASKS

def get_task_count():
    """Get the total number of tasks"""
    return len(INTERFACE_4_TASKS)
