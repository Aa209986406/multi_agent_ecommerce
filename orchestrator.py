from agents.compliance import compliance_check
from agents.logistics import track_logistics
from agents.aftersales import handle_aftersales
from agents.review import review_and_optimize

async def handle_order(order):

    context = {
        "order": order.dict(),
        "logs": []
    }

    compliance_result = await compliance_check(context)
    context["compliance"] = compliance_result

    logistics_result = await track_logistics(context)
    context["logistics"] = logistics_result

    aftersales_result = await handle_aftersales(context)
    context["aftersales"] = aftersales_result

    review_result = await review_and_optimize(context)

    return {
        "status": "success",
        "data": context,
        "review": review_result
    }
