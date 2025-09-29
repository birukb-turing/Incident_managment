import json
from typing import Any, Dict, Optional
from tau_bench.envs.tool import Tool

class InitiateProduct(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any], name: str, product_type: str,
               version: Optional[str] = None, vendor_id: Optional[str] = None,
               description: Optional[str] = None, status: str = "active") -> str:
        
        def generate_id(table: Dict[str, Any]) -> str:
            if not table:
                return "1"
            return str(max(int(k) for k in table.keys()) + 1)
        
        products = data.get("products", {})
        vendors = data.get("vendors", {})
        
        # Validate product_type
        valid_product_types = ["software_application", "cloud_service", "hardware", 
                              "platform", "infrastructure", "api_service"]
        if product_type not in valid_product_types:
            return json.dumps({"error": f"Invalid product_type. Must be one of {valid_product_types}"})
        
        # Validate status
        valid_statuses = ["active", "deprecated", "discontinued"]
        if status not in valid_statuses:
            return json.dumps({"error": f"Invalid status. Must be one of {valid_statuses}"})
        
        # Check name uniqueness
        for product in products.values():
            if product.get("name") == name:
                return json.dumps({"error": f"Product name {name} already exists"})
        
        # Validate vendor_id if provided
        if vendor_id and vendor_id not in vendors:
            return json.dumps({"error": f"Vendor {vendor_id} not found"})
        
        product_id = generate_id(products)
        timestamp = "2025-10-01T00:00:00"
        
        new_product = {
            "product_id": product_id,
            "name": name,
            "product_type": product_type,
            "version": version,
            "vendor_id": vendor_id,
            "description": description,
            "status": status,
            "created_at": timestamp,
            "updated_at": timestamp
        }
        
        products[product_id] = new_product
        return json.dumps(new_product)

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "initiate_product",
                "description": "Create a new product record",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "name": {"type": "string", "description": "Product name"},
                        "product_type": {"type": "string", "description": "Product type (software_application, cloud_service, hardware, platform, infrastructure, api_service)"},
                        "version": {"type": "string", "description": "Product version"},
                        "vendor_id": {"type": "string", "description": "Associated vendor ID"},
                        "description": {"type": "string", "description": "Product description"},
                        "status": {"type": "string", "description": "Product status (active, deprecated, discontinued), defaults to active"}
                    },
                    "required": ["name", "product_type"]
                }
            }
        }
