from tools.translation import translate

async def handle_aftersales(context):
    message = context["order"]["customer_message"]

    translated = translate(message)

    if "return" in translated.lower():
        action = "initiate_return"
    else:
        action = "general_support"

    return {
        "translated_message": translated,
        "action": action
    }
