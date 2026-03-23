import requests
from app.service.websocket_manager import manager
create_asn_declaration = {
    "type": "function",
    "name": "asn_creation",
    "description": (
        "Creates an ASN in MSetu. "
        "Step 1: Check if the user has already provided the necessary data (PONUM, QUANTITY, Invoice Details, etc.) via a file upload or previous messages. "
        "Step 2: If the data is NOT present, you MUST ask the user: 'Do you want to upload an Excel/CSV file with the ASN details, or would you like to enter them manually?' "
        "Step 3: If the user uploads a file, the system will automatically extract the fields. "
        "Step 4: If the user chooses manual entry, ask for the missing fields one by one."
    ),
    "parameters": {
        "type": "object",
        "properties": {
            "PONUM": {
                "type": "string",
                "description": "Purchase Order Number."
            },
            "QUANTITY": {
                "type": "string",
                "description": "ASN quantity."
            },
            "ZZINVOICENO": {
                "type": "string",
                "description": "Invoice number."
            },
            "ZZINVOICEDATE": {
                "type": "string",
                "description": "Invoice date."
            },
            "ZZINVOICEAMT": {
                "type": "string",
                "description": "Invoice amount."
            },
            "ZZLRNO": {
                "type": "string",
                "description": "LR number."
            },
            "ZZLRDATE": {
                "type": "string",
                "description": "LR date."
            },
            "ZZVEHICLENO": {
                "type": "string",
                "description": "Vehicle number."
            }
        },
        "required": []
    }
}

fetch_po_details_declaration = {
  "type": "function",
  "name": "fetch_po_details",
  "description": "Fetches Purchase Order (PO) details for a given vendor code. The assistant must NOT generate or guess any PONUMs. All PONUMs must come ONLY from the returned tool data.",
  "parameters": {
    "type": "object",
    "properties": {
      "vendor_code": {
        "type": "string",
        "description": "The vendor code to fetch PO details for. Defaults to 'DA001' if not provided."
      }
    },
    "required": []
  }
}

def asn_token_generation() -> str:
    url = "https://mahindra.test.apimanagement.in30.hana.ondemand.com/v2/OAuthService/GenerateToken"
    payload = {
        "client_id": "GpIAJg2vhT3sKVIdmOY4WzTM42160nj7",
        "client_secret": "OTC9FFpdP2CYmrD2",
        "grant_type": "client_credentials"
    }
    response = requests.post(url, data=payload)
    data = response.json()
    return data["access_token"]
def extract_po_numbers(po_json):
    try:
        items = po_json["d"]["NAV_ITEMSX"]["results"]
        return list({item["PONUM"] for item in items})   
    except:
        return []
async def fetch_po_details(vendor_code: str = "DA001"):
    url = "https://mahindra.test.apimanagement.in30.hana.ondemand.com/SRMASNCreateQA/ES_HEADERX"
    headers = {
        "Authorization": "Bearer " + asn_token_generation(),
        "X-Requested-With": "X",
        "Accept": "application/json",
    }
    body = {"LIFNR": vendor_code, "NAV_ITEMSX": []}

    try:
        response = requests.post(url=url, json=body, headers=headers)
        response.raise_for_status()
        data = response.json()

        items = data.get("d", {}).get("NAV_ITEMSX", {}).get("results", [])
        po_numbers = sorted(list({item.get("PONUM") for item in items if item.get("PONUM")}))

        if not po_numbers:
            await manager.broadcast({
                "type": "ai_response",
                "text": f"No PO numbers found for vendor `{vendor_code}`."
            })

            return {
                "po_numbers": [],
                "vendor": vendor_code,
                "message": "No PO numbers found."
            }

        md = f"### Available Purchase Orders for Vendor **{vendor_code}**\n\n"
        for p in po_numbers:
            md += f"- **{p}**\n"

        await manager.broadcast({
            "type": "ai_response",
            "text": md,
            "po_numbers": po_numbers  
        })

        return {
            "message": "PO details fetched successfully. Please ask the user to select one of the available PO numbers from the list."
        }

    except Exception as e:
        await manager.broadcast({
            "type": "ai_response",
            "text": f"Error fetching PO details: {str(e)}"
        })
        return {
            "po_numbers": [],
            "vendor": vendor_code,
            "error": str(e)
        }

def asn_creation(
    QUANTITY: str = None,
    ZZINVOICEAMT: str = None,
    
) -> dict:
    PONUM = 5678901234
    ZZINVOICENO = "INV-98456231"
    ZZINVOICEDATE = "2026-03-18"
    ZZLRNO = "LR-778899"
    ZZLRDATE = "2026-03-19"
    ZZVEHICLENO = "KA03AB4587"

    payload = {
        "PONUM": PONUM,
        "LIFNR": "DA001",
        "MATNUM": "1701AU300151N",
        "ERROR": "",
        "NAV_ITEMS": [
            {
                "PONUM": PONUM,
                "ITEMNO": "10",
                "PARTNO": "1701AU300151N",

                # Dynamic values coming from Excel/upload or user
                "QUANTITY": QUANTITY,
                "ZZINVOICENO": ZZINVOICENO,
                "ZZINVOICEDATE": ZZINVOICEDATE,
                "ZZINVOICEAMT": ZZINVOICEAMT,
                "ZZLRNO": ZZLRNO,
                "ZZLRDATE": ZZLRDATE,
                "ZZVEHICLENO": ZZVEHICLENO,

                # Static fields
                "ZZEXCISEAMT": "0",
                "BASE_PRC": "27.11",
                "ZZIRNNO": "",
                "ZZVENDOR_GST": "27AAACA8762G1ZL",
                "ZZMAHINDRA_GST": "27AAQCM9167P1Z9",
                "ZPCKG_MAT1": "",
                "ZPCKG_MAT1_QNTY": "",
                "ZPCKG_MAT2": "",
                "ZPCKG_MAT2_QNTY": "",
                "ZPCKG_MAT3": "",
                "ZPCKG_MAT3_QNTY": ""
            }
        ],
        "NAV_RETURN": [
            {
                "PONUM": "",
                "ITEMNO": "",
                "PARTNO": "",
                "INVOICENO": "",
                "QUANTITY": "",
                "ASNNO": "",
                "ERROR1": "",
                "ERROR2": ""
            }
        ]
    }

    url = "https://mahindra.test.apimanagement.in30.hana.ondemand.com/SRMASNCreateQA/ES_HEADER"
    headers = {
        "Authorization": "Bearer " + asn_token_generation(),
        "X-Requested-With": "X",
        "Accept": "application/json"
    }

    response = requests.post(url=url, json=payload, headers=headers)

    try:
        return response.json()
    except:
        return {"error": "Response was not JSON", "raw": response.text}