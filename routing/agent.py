import json
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
client = genai.Client()

def classify_bill(bill_data):
    prompt = f"Classify this utility bill into EXACTLY ONE category: STANDARD, ADJUSTED, or EMERGENCY.\nBill: {json.dumps(bill_data)}"
    
    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash",
            contents=prompt,
            config=types.GenerateContentConfig(
                temperature=0,
                response_mime_type="application/json",
                response_schema={"type": "OBJECT", "properties": {"category": {"type": "STRING"}}}
            )
        )

    except Exception as e:
        return f"System Escalation: Invalid model response. Error: {str(e)}"

    return json.loads(response.text).get("category", "STANDARD")

def route_bill(bill_data):
    category = classify_bill(bill_data)
    print(f"[Router] Model classified bill as: {category}")
    
    if category == "STANDARD":
        return "Executing standard approval workflow..."
    elif category == "ADJUSTED":
        return "Routing to billing adjustments queue..."
    elif category == "EMERGENCY":
        return "Triggering immediate manual review for emergency notes."
    
    return "Fallback: Unhandled category."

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

print("--- Routing Agent Result ---")
print(route_bill(test_bill))