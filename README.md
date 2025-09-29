# Incident Management Domain (Tau-Bench)

## Structure

```
envs/incident_management/
├── __init__.py            # Environment loader (get_env)
├── rules.py               # Business rules from SOP
├── policy.md              # Incident/Problem/Change/SLA policy
├── wiki.md / wiki.py      # Domain overview + accessor
├── data/                  # Seeded JSON “DBs”
│   ├── users.json
│   ├── clients.json
│   ├── vendors.json
│   ├── products.json
│   ├── infrastructure_components.json
│   ├── subscriptions.json
│   ├── slas.json
│   ├── incidents.json
│   ├── problem_tickets.json
│   ├── change_requests.json
│   ├── work_orders.json
│   ├── communications.json
│   ├── performance_metrics.json
│   ├── knowledge_base_articles.json
│   ├── post_incident_reviews.json
│   └── audit_logs.json
└── tools/                 # Tool interfaces (1–5)
    ├── __init__.py        # Exports ALL_TOOLS_INTERFACE_1..5
    ├── interface_1/       # Baseline verbs (create/get/manage/update)
    ├── interface_2/       # Alt verbs (build/fetch/administer/construct)
    ├── interface_3/       # Alt verbs (add/retrieve/handle/produce)
    ├── interface_4/       # Alt verbs (initiate/query/govern/compose)
    └── interface_5/       # Alt verbs (launch/lookup/supervise/form)
```


##  Tools & Interfaces

Each interface exposes **35 APIs** (25 set / 10 get) with identical behavior but different verb naming to test generalization.
All tools:

* `invoke(data, **kwargs) -> str` returning JSON string
* `get_info()` (OpenAPI-style description)
* **Validation-first:** roles, existence, enums
* **Audit logging:** automatic write to `audit_logs`

## Data & Schema

* String IDs (“1”, “2”, …)
* FK integrity (no orphans)
* Timestamps sane (`created_at ≤ updated_at`)
* Enums constrained to policy (e.g., incident severity P1–P4)
