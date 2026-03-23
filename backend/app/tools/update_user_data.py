import requests
import re
from app.tools.common_tools import jwt

update_user_data_declaration = {
    "type": "function",
    "name": "update_user_data",
    "description": "Updates the user's profile information in MSetu. Provide only the fields you want to update.",
    "parameters": {
        "type": "object",
        "properties": {
            "mobilePhone": {"type": "string"},
            "mail": {"type": "string"},
            "businessPhones": {"type": "string"},
            "emailId": {"type": "string"},
            "firstName": {"type": "string"},
            "surname": {"type": "string"},
            "displayName": {"type": "string"}
        }
    }
}

def normalize_phone(phone):
    if not phone:
        return None
    
    phone = re.sub(r'[\s\-]', '', phone.strip())
    if phone.startswith('+91') and len(phone) == 13:
        return phone
    if phone.startswith('0') and len(phone) == 11:
        return '+91' + phone[1:]
    if len(phone) == 10 and phone.isdigit():
        return '+91' + phone
    
    return None

def is_valid_email(email):
    """Simple email validation."""
    return '@' in email and '.' in email.split('@')[-1]

def update_user_data(**kwargs):
    defaults = {
        "mobilePhone": "9997223957",
        "mail": "Himanshu.panwar@sandhar.com",
        "businessPhones": "9997223947",
        "emailId": "DS407MND-K@mahindraext.com",
        "firstName": "HIMANSHU",
        "surname": "PANWAR",
        "displayName": "SANDHAR AUTOMOTIVES"
    }
    
    for key, value in kwargs.items():
        if not value:
            continue
            
        if key in ['mobilePhone', 'businessPhones']:
            normalized = normalize_phone(value)
            if not normalized:
                return {"error": f"Invalid phone number: {value}"}
            defaults[key] = normalized
            
        elif key in ['mail', 'emailId']:
            if not is_valid_email(value):
                return {"error": f"Invalid email: {value}"}
            defaults[key] = value
            
        elif key in ['firstName', 'surname', 'displayName']:
            defaults[key] = value.strip()
    
    url = "https://msetu-uat.m-devsecops.com/MSetu/api/Login/UpdateUserData"
    
    try:
        headers = {"Authorization": f"Bearer {jwt()}"}
        response = requests.post(url, json=defaults, headers=headers, timeout=10)
        
        result = {"status_code": response.status_code}
        
        try:
            result["data"] = response.json()
        except:
            result["raw"] = response.text
            
        if not response.ok:
            result["error"] = "API request failed"
        print("update user data", result)
        return result
        
    except Exception as e:
        return {"error": "Request failed", "details": str(e)}