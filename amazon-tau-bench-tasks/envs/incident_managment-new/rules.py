"""
Incident Management Domain Rules

This module contains all the rules and guidelines for the incident management domain
extracted from the aggregated policy. These rules define the business logic and
constraints that govern the behavior of the incident management system.
"""

# Incident Management Rules
INCIDENT_RULES = [
    "All incidents must be logged with a unique identifier and timestamp",
    "Incidents must be categorized as either Critical, High, Medium, or Low severity",
    "Critical incidents must be escalated within 15 minutes of detection",
    "High severity incidents must be escalated within 1 hour of detection",
    "Medium severity incidents must be escalated within 4 hours of detection",
    "Low severity incidents must be escalated within 24 hours of detection",
    "All incidents must have a clear description and impact assessment",
    "Incidents must be assigned to appropriate technical specialists based on category",
    "Incident status must be updated at least every 4 hours during business hours",
    "All incident communications must be logged in the ticketing system",
    "Incidents must be resolved within the agreed SLA timeframes",
    "Post-incident reviews must be conducted for all Critical and High severity incidents",
    "Incident resolution must include root cause analysis when applicable",
    "All incident-related changes must be documented and approved",
    "Incident data must be retained for a minimum of 2 years for audit purposes"
]

# Change Management Rules
CHANGE_RULES = [
    "All changes must be requested through the formal change request process",
    "Emergency changes must be approved by the Change Manager or designated authority",
    "Standard changes must follow the pre-approved change procedure",
    "All changes must have a clear business justification and risk assessment",
    "Changes must be tested in a non-production environment before implementation",
    "Change implementation must be scheduled during approved maintenance windows",
    "All changes must have a rollback plan documented",
    "Change implementation must be monitored and verified",
    "Failed changes must be rolled back immediately",
    "All change activities must be documented and auditable",
    "Change requests must be reviewed and approved by appropriate stakeholders",
    "Changes affecting critical systems require additional approval levels",
    "Change implementation must not impact service availability beyond agreed thresholds",
    "All change-related incidents must be linked to the original change request",
    "Change success must be measured and reported regularly"
]

# Problem Management Rules
PROBLEM_RULES = [
    "Problems must be identified through incident analysis and trend monitoring",
    "All problems must be logged with a unique identifier and priority level",
    "Problem priority must be based on business impact and urgency",
    "Root cause analysis must be conducted for all High and Critical priority problems",
    "Workarounds must be documented and communicated to affected users",
    "Permanent fixes must be implemented through the change management process",
    "Problems must be reviewed regularly until permanent resolution",
    "Problem resolution must be verified and tested before closure",
    "All problem-related incidents must be linked to the problem record",
    "Problem data must be analyzed for trend identification and prevention",
    "Known errors must be documented in the knowledge base",
    "Problem management must work closely with incident management",
    "Problem resolution timeframes must be defined and monitored",
    "All problem activities must be documented and auditable",
    "Problem management metrics must be reported regularly"
]

# Service Level Management Rules
SLA_RULES = [
    "Service Level Agreements must be defined for all critical services",
    "SLA targets must be measurable and achievable",
    "SLA performance must be monitored and reported monthly",
    "SLA breaches must be investigated and corrective actions taken",
    "SLA targets must be reviewed annually and updated as needed",
    "SLA performance must be communicated to stakeholders regularly",
    "SLA exceptions must be documented and approved by management",
    "SLA metrics must be used for continuous improvement",
    "SLA compliance must be included in performance evaluations",
    "SLA targets must consider business hours and time zones",
    "SLA escalation procedures must be defined and communicated",
    "SLA performance must be benchmarked against industry standards",
    "SLA data must be retained for trend analysis and reporting",
    "SLA reviews must include stakeholder feedback and input",
    "SLA improvements must be implemented based on performance data"
]

# Communication Management Rules
COMMUNICATION_RULES = [
    "All incident communications must be logged in the ticketing system",
    "Communication templates must be used for consistency and efficiency",
    "Stakeholders must be notified of incident status changes promptly",
    "Communication must be clear, concise, and appropriate for the audience",
    "All communications must be professional and respectful",
    "Communication channels must be appropriate for the urgency and impact",
    "Communication must include relevant technical details and business impact",
    "Follow-up communications must be sent after incident resolution",
    "Communication preferences must be documented and respected",
    "Communication must comply with data protection and privacy regulations",
    "Communication must be accessible to all stakeholders",
    "Communication must be timely and accurate",
    "Communication must be consistent across all channels",
    "Communication must be documented for audit purposes",
    "Communication must support the overall incident management process"
]

# Knowledge Management Rules
KNOWLEDGE_RULES = [
    "All knowledge base articles must be reviewed and approved before publication",
    "Knowledge articles must be accurate, current, and relevant",
    "Knowledge articles must be searchable and easily discoverable",
    "Knowledge articles must be updated when processes or procedures change",
    "Knowledge articles must include clear step-by-step instructions",
    "Knowledge articles must be categorized and tagged appropriately",
    "Knowledge articles must be version controlled and change tracked",
    "Knowledge articles must be accessible to authorized users only",
    "Knowledge articles must be reviewed annually for accuracy and relevance",
    "Knowledge articles must support incident resolution and problem management",
    "Knowledge articles must be written in clear, non-technical language when appropriate",
    "Knowledge articles must include troubleshooting steps and common issues",
    "Knowledge articles must be linked to related incidents and problems",
    "Knowledge articles must be measured for effectiveness and usage",
    "Knowledge articles must be maintained by subject matter experts"
]

# Quality Assurance Rules
QUALITY_RULES = [
    "All incident resolutions must be verified before closure",
    "First call resolution rate must be measured and improved continuously",
    "Customer satisfaction must be measured for all resolved incidents",
    "Incident resolution quality must be reviewed regularly",
    "Process compliance must be monitored and enforced",
    "Documentation quality must be assessed and improved",
    "Timeliness of incident handling must be measured against SLAs",
    "Quality metrics must be reported to management regularly",
    "Quality improvements must be identified and implemented",
    "Quality standards must be defined and communicated to all staff",
    "Quality training must be provided to all incident management staff",
    "Quality reviews must be conducted for all critical incidents",
    "Quality feedback must be collected from stakeholders regularly",
    "Quality processes must be continuously improved",
    "Quality performance must be included in staff evaluations"
]

# Security and Compliance Rules
SECURITY_RULES = [
    "All incident data must be protected according to data classification levels",
    "Access to incident data must be role-based and auditable",
    "Incident data must be encrypted in transit and at rest",
    "Data retention policies must be enforced for all incident records",
    "Audit trails must be maintained for all incident management activities",
    "Security incidents must be handled according to security procedures",
    "Personal data must be protected according to privacy regulations",
    "Incident data must be backed up regularly and securely",
    "Access controls must be reviewed and updated regularly",
    "Security training must be provided to all incident management staff",
    "Security incidents must be reported to appropriate authorities",
    "Security policies must be enforced throughout the incident lifecycle",
    "Security monitoring must be in place for all incident management systems",
    "Security reviews must be conducted regularly",
    "Security compliance must be verified through regular audits"
]

# Performance Management Rules
PERFORMANCE_RULES = [
    "Key performance indicators must be defined and measured regularly",
    "Performance metrics must be reported to stakeholders monthly",
    "Performance targets must be realistic and achievable",
    "Performance data must be analyzed for trends and improvements",
    "Performance reviews must be conducted quarterly",
    "Performance improvements must be identified and implemented",
    "Performance benchmarking must be conducted against industry standards",
    "Performance training must be provided to improve capabilities",
    "Performance incentives must be aligned with business objectives",
    "Performance data must be used for decision making and planning",
    "Performance issues must be addressed promptly and effectively",
    "Performance standards must be communicated to all staff",
    "Performance measurement must be fair and consistent",
    "Performance feedback must be provided regularly to staff",
    "Performance management must support continuous improvement"
]

# Integration Rules
INTEGRATION_RULES = [
    "Incident management must integrate with change management processes",
    "Incident management must integrate with problem management processes",
    "Incident management must integrate with configuration management",
    "Incident management must integrate with monitoring and alerting systems",
    "Incident management must integrate with knowledge management systems",
    "Integration points must be documented and maintained",
    "Integration testing must be conducted regularly",
    "Integration issues must be resolved promptly",
    "Integration performance must be monitored and optimized",
    "Integration changes must be managed through change control",
    "Integration security must be maintained and audited",
    "Integration data must be synchronized and consistent",
    "Integration processes must be automated where possible",
    "Integration documentation must be kept current",
    "Integration training must be provided to relevant staff"
]

# All Rules Combined
ALL_RULES = (
    INCIDENT_RULES +
    CHANGE_RULES +
    PROBLEM_RULES +
    SLA_RULES +
    COMMUNICATION_RULES +
    KNOWLEDGE_RULES +
    QUALITY_RULES +
    SECURITY_RULES +
    PERFORMANCE_RULES +
    INTEGRATION_RULES
)

# Rule Categories for Reference
RULE_CATEGORIES = {
    "incident": INCIDENT_RULES,
    "change": CHANGE_RULES,
    "problem": PROBLEM_RULES,
    "sla": SLA_RULES,
    "communication": COMMUNICATION_RULES,
    "knowledge": KNOWLEDGE_RULES,
    "quality": QUALITY_RULES,
    "security": SECURITY_RULES,
    "performance": PERFORMANCE_RULES,
    "integration": INTEGRATION_RULES
}

def get_rules_by_category(category):
    """Get rules for a specific category"""
    return RULE_CATEGORIES.get(category, [])

def get_all_rules():
    """Get all rules as a single list"""
    return ALL_RULES

def get_rule_count():
    """Get the total number of rules"""
    return len(ALL_RULES)

def search_rules(keyword):
    """Search for rules containing a specific keyword"""
    return [rule for rule in ALL_RULES if keyword.lower() in rule.lower()]
