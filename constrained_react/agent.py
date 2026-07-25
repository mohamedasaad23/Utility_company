import json
from dotenv import load_dotenv
from pydantic import BaseModel
from typing import Literal
from google import genai
from google.genai import types

load_dotenv()
client = genai.Client()

class AgentAction(BaseModel):
    thought: str
    action: Literal["verify_math", "analyze_notes", "escalate", "approve"]
    is_completed: bool

MAX_ITERATIONS = 3

def process_bill_constrained(bill):
    iterations = 0
    
    while iterations < MAX_ITERATIONS:
        print(f"\n[Iteration {iterations + 1}]")
        prompt = f"Analyze this bill: {bill}. Current iteration: {iterations + 1}. What is your next logical step?"
        
        try:
            response = client.models.generate_content(
                model="gemini-3.5-flash",
                contents=prompt,
                config=types.GenerateContentConfig(
                    temperature=0,
                    response_mime_type="application/json",
                    response_schema=AgentAction,
                )
            )
            
            step = json.loads(response.text)
            print(f"Thought: {step['thought']}")
            print(f"Action: {step['action']}")
            
            if step['is_completed'] or step['action'] in ["escalate", "approve"]:
                return "Workflow successfully terminated by agent."

        except Exception as e:
            return f"System Escalation: Invalid model response. Error: {str(e)}"
            
        iterations += 1
        
    return "System Escalation: MAX_ITERATIONS limit hit. Handing to human operator."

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

print("--- Constrained ReAct Agent Result ---")
print(process_bill_constrained(test_bill))