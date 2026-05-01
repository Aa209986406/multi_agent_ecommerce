from tools.customs_api import get_customs_rules

async def compliance_check(context):
    order = context["order"]

    rules = get_customs_rules(order["destination_country"])

    risk = "low"
    if order["category"] not in rules["allowed_categories"]:
        risk = "high"

    return {
        "risk_level": risk,
        "declaration": {
            "product": order["product_name"],
            "category": order["category"]
        }
    }
