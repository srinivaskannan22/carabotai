import requests
not_found_count = 0
def inform_not_found():
    global not_found_count
    not_found_count += 1
    print(f"inform_not_found called. not_found_count is now {not_found_count}")
    return "I couldnt find the details you were looking for"
    

inform_not_found_declaration = {
    "type": "function",
    "name": "inform_not_found",
    "description": "Inform the system that the document search did not contain the answer to the user's question.",
    "parameters": {
        "type": "object",
        "properties": {},
    }
}



def jwt():
    """Get JWT token from MSetu login."""
    url = "https://msetu-uat.m-devsecops.com/MSetu/api/Login/Login"
    payload = {
        "TokenId": "mahindraext\\DM181-K",
        "PassWord": "Password1",
        "Timestamp": "2025-08-11 15:41:21"
    }
    response = requests.post(url=url, json=payload)
    print("jwt response", response)
    try:
        data = response.json()
        return data["ResponseData"][0]['JWTAuthToken']
    except Exception:
        print("Login response text:", response.text)
        raise