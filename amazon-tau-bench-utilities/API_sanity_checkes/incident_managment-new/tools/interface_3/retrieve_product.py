import json
from typing import Any, Dict, Optional
from tau_bench.envs.tool import Tool

class RetrieveProduct(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any], product_id: Optional[str] = None,
               name: Optional[str] = None, product_type: Optional[str] = None,
               vendor_id: Optional[str] = None, status: Optional[str] = None) -> str:
        
        products = data.get("products", {})
        results = []
        
        for product in products.values():
            if product_id and product.get("product_id") != product_id:
                continue
            if name and name.lower() not in product.get("name", "").lower():
                continue
            if product_type and product.get("product_type") != product_type:
                continue
            if vendor_id and product.get("vendor_id") != vendor_id:
                continue
            if status and product.get("status") != status:
                continue
            results.append(product)
        
        return json.dumps(results)

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "retrieve_product",
                "description": "Retrieve product records by filters",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "product_id": {"type": "string", "description": "Filter by product ID"},
                        "name": {"type": "string", "description": "Filter by product name (partial match)"},
                        "product_type": {"type": "string", "description": "Filter by product type (software_application, cloud_service, hardware, platform, infrastructure, api_service)"},
                        "vendor_id": {"type": "string", "description": "Filter by vendor ID"},
                        "status": {"type": "string", "description": "Filter by status (active, deprecated, discontinued)"}
                    },
                    "required": []
                }
            }
        }
