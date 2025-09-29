import json
from typing import Any, Dict, Optional
from tau_bench.envs.tool import Tool

class RetrieveVendor(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any], vendor_id: Optional[str] = None,
               name: Optional[str] = None, vendor_type: Optional[str] = None,
               status: Optional[str] = None) -> str:
        
        vendors = data.get("vendors", {})
        results = []
        
        for vendor in vendors.values():
            if vendor_id and vendor.get("vendor_id") != vendor_id:
                continue
            if name and name.lower() not in vendor.get("name", "").lower():
                continue
            if vendor_type and vendor.get("vendor_type") != vendor_type:
                continue
            if status and vendor.get("status") != status:
                continue
            results.append(vendor)
        
        return json.dumps(results)

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "retrieve_vendor",
                "description": "Retrieve vendor records by filters",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "vendor_id": {"type": "string", "description": "Filter by vendor ID"},
                        "name": {"type": "string", "description": "Filter by vendor name (partial match)"},
                        "vendor_type": {"type": "string", "description": "Filter by vendor type (software_provider, hardware_provider, cloud_service, consulting, support_services, telecom, security)"},
                        "status": {"type": "string", "description": "Filter by status (active, inactive, suspended)"}
                    },
                    "required": []
                }
            }
        }
