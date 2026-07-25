from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client()

def analyze_bill_unconstrained(bill):
    prompt = f"""
        You are a Utility Billing Agent. Review the following bill details.
        Decide whether to APPROVE, FLAG, or DISPUTE it based on the math and notes.
        Provide your reasoning step-by-step.

        Bill: {bill}
    """

    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash",
            contents=prompt
        )

    except Exception as e:
        return f"System Escalation: Invalid model response. Error: {str(e)}"

    return response.text

test_bill = {
    "account_id": "G-9021",
    "consumption_kwh": 4200,
    "total_amount": 1450,
    "line_items": [
        {"item": "Standard Energy Use", "cost": 800},
        {"item": "Retroactive Surcharge Adjustment", "cost": 650}
    ],
    "notes": "Client requested emergency meter bypass for maintenance"
}

print("--- Unconstrained Agent Result ---")
print(analyze_bill_unconstrained(test_bill))