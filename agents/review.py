async def review_and_optimize(context):

    issues = []

    if context["compliance"]["risk_level"] == "high":
        issues.append("compliance risk detected")

    if context["logistics"]["delay_risk"]:
        issues.append("logistics delay risk")

    return {
        "issues": issues,
        "suggestion": "optimize supplier or shipping route"
    }
