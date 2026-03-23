from app.tools.common_tools import jwt
import requests
from app.service.websocket_manager import manager

msetu_payment_declaration = {
    "type": "function",
    "name": "msetu_payment",
    "description": "Fetches payment data from MSetu BigQuery API for a given date range and returns it as a formatted table.",
    "parameters": {
        "type": "object",
        "properties": {
            "start_date": {
                "type": "string",
                "description": "Start date in YYYY-MM-DD format"
            },
            "end_date": {
                "type": "string",
                "description": "End date in YYYY-MM-DD format"
            }
        },
        "required": ["start_date", "end_date"]
    }
}


async def msetu_payment(start_date: str, end_date: str):
    url = 'https://msetu-uat.m-devsecops.com/MSetu/api/BigQueryAPI/BQPayment'
    headers = {
        "Authorization": "Bearer " + jwt(),
    }
    payload = {
        "PageNo": 1,
        "PageSize": 10,
        "otherConditions": f"CLEAR_DATE >= '{start_date}' and CLEAR_DATE <= '{end_date}'",
        "SR_GR_NO": "",
        "VendorCodes": ""
    }
    response = requests.post(url, headers=headers, json=payload)
    data = response.json()

    rows = data.get("ResponseData", {}).get("data", {}).get("rows", [])
    if not rows:
        return {"result": f"No payment data found between {start_date} and {end_date}."}
    headers_list = [
        "rn", "SR_VENDOR", "SR_GR_NO", "PLANT", "PLANT_TEXT",
        "AC_DOC_NO", "OI_EBELN", "SR_DATE", "PSTNG_DATE",
        "NETDUEDATE", "CLEAR_DATE", "SR_INVAMT", "SR_CLRAMT"
    ]
    md = []
    md.append("| " + " | ".join(headers_list) + " |")
    md.append("|" + "----|" * len(headers_list))
    for r in rows:
        row_data = [str(r.get(h, "")) for h in headers_list]
        md.append("| " + " | ".join(row_data) + " |")

    markdown_table = "\n".join(md)

    await manager.broadcast({"type": "ai_transcript", "text": markdown_table})

    result = (
    '{'
    f'"table_data": "{markdown_table}", '
    f'"message": "Found {len(rows)} payment records between {start_date} and {end_date}.", '
    f'"instruction": "Please display this table data to the user in a readable format."'
    '}'
    )

    return result
