validate_customer_representative_request_declaration = {
    "type": "function",
    "name": "validate_customer_representative_request",
    "description": "Validate if the user wants to speak to a customer representative and handle their response.",
    "parameters": {
        "type": "object",
        "properties": {
            "user_wants_representative": {
                "type": "boolean",
                "description": "True if user wants to speak to a customer representative, False if they want to continue with the bot"
            }
        },
        "required": ["user_wants_representative"]
    }
}

def validate_customer_representative_request(user_wants_representative: bool) -> dict:
    
    if user_wants_representative:
        print("User confirmed they want to speak to a customer representative")
        return True
    else:
        return False