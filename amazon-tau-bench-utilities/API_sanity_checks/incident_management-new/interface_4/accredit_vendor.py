import json
from typing import Any, Dict, Optional
from tau_bench.envs.tool import Tool

class AccreditVendor(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any], name: str, vendor_type: str, 
               contact_email: str, contact_phone: str, address: Optional[str] = None,
               country: Optional[str] = None, primary_contact_name: Optional[str] = None,
               status: str = "active") -> str:
        
        def generate_id(table: Dict[str, Any]) -> str:
            if not table:
                return "1"
            return str(max(int(k) for k in table.keys()) + 1)
        
        vendors = data.get("vendors", {})
        
        # Validate vendor_type
        valid_vendor_types = ["software_provider", "hardware_provider", "cloud_service", 
                             "consulting", "support_services", "telecom", "security"]
        if vendor_type not in valid_vendor_types:
            return json.dumps({"error": f"Invalid vendor_type. Must be one of {valid_vendor_types}"})
        
        # Validate status
        valid_statuses = ["active", "inactive", "suspended"]
        if status not in valid_statuses:
            return json.dumps({"error": f"Invalid status. Must be one of {valid_statuses}"})
        
        # Check name uniqueness
        for vendor in vendors.values():
            if vendor.get("name") == name:
                return json.dumps({"error": f"Vendor name {name} already exists"})
        
        # Check contact_email uniqueness
        for vendor in vendors.values():
            if vendor.get("contact_email") == contact_email:
                return json.dumps({"error": f"Contact email {contact_email} already exists"})
        
        vendor_id = generate_id(vendors)
        timestamp = "2025-10-01T00:00:00"
        
        new_vendor = {
            "vendor_id": vendor_id,
            "name": name,
            "vendor_type": vendor_type,
            "contact_email": contact_email,
            "contact_phone": contact_phone,
            "address": address,
            "country": country,
            "primary_contact_name": primary_contact_name,
            "status": status,
            "created_at": timestamp,
            "updated_at": timestamp
        }
        
        vendors[vendor_id] = new_vendor
        return json.dumps(new_vendor)

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "accredit_vendor",
                "description": "Register a new vendor",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "name": {"type": "string", "description": "Vendor name"},
                        "vendor_type": {"type": "string", "description": "Vendor type (software_provider, hardware_provider, cloud_service, consulting, support_services, telecom, security)"},
                        "contact_email": {"type": "string", "description": "Contact email address"},
                        "contact_phone": {"type": "string", "description": "Contact phone number"},
                        "address": {"type": "string", "description": "Vendor address"},
                        "country": {"type": "string", "description": "Country"},
                        "primary_contact_name": {"type": "string", "description": "Primary contact name"},
                        "status": {"type": "string", "description": "Vendor status (active, inactive, suspended), defaults to active"}
                    },
                    "required": ["name", "vendor_type", "contact_email", "contact_phone"]
                }
            }
        }
