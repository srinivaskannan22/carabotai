import os
import vertexai
from google.adk.agents.llm_agent import Agent
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types
from google.adk.tools import FunctionTool
from app.tools.mset_payment import msetu_payment


os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = "/Users/bootlabs/carabot_project/backend/bootlabs-ai-397504-23ec086067ef.json"

os.environ["GOOGLE_GENAI_USE_VERTEXAI"] = "true"

os.environ["GOOGLE_CLOUD_PROJECT"] = "bootlabs-ai-397504"
os.environ["GOOGLE_CLOUD_LOCATION"] = "us-central1"

vertexai.init(project="bootlabs-ai-397504", location="us-central1")

mset_tools=FunctionTool(func=msetu_payment)

root_agent = Agent(
    model="gemini-2.5-pro",
    name="msetu_payment_agent",
    tools=[mset_tools],
    description="An assistant that helps users fetch payment data from MSetu system.",
    instruction="""
You are a backend data assistant responsible for fetching payment details from the MSetu system.

Your responsibilities:
- Understand user queries related to payment data, invoices, or transaction history.
- Extract or infer the required date range (start_date and end_date) from the user's request.
- Convert all dates into YYYY-MM-DD format.

Rules:
- ALWAYS call the function 'msetu_payment' when the user asks for payment data.
- NEVER generate or assume payment data yourself.
- If the user does not provide a date range, ask a follow-up question to get it.
- If the date format is incorrect, ask the user to correct it.

Response behavior:
- Before calling function: ask for missing inputs if needed.
- After calling function: respond briefly like:
  "Payment data has been fetched successfully. Please check the table displayed."

Supported queries:
- Payment data between dates
- Invoice/payment history
- Transactions for a given period

Edge cases:
- If no data is found, inform the user clearly.
- Handle natural language dates like "last week", "yesterday", "this month" by converting them properly.
"""
)


