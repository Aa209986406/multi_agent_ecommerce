from tools.logistics_api import get_tracking_info

async def track_logistics(context):
    order = context["order"]

    tracking = get_tracking_info(order["order_id"])

    delay_risk = False
    if tracking["status"] == "delayed":
        delay_risk = True

    return {
        "tracking": tracking,
        "delay_risk": delay_risk
    }
