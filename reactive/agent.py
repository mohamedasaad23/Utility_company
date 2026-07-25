bill_test = {
    "account_id": "G-9021",
    "consumption_kwh": 4200,
    "total_amount": 1450,
    "line_items": [
        {"item": "Standard Energy Use", "cost": 800},
        {"item": "Retroactive Surcharge Adjustment", "cost": 650}
    ],
    "notes": "Client requested emergency meter bypass for maintenance"
}

def reactive_agent(bill):
    cost = bill.get("total_amount", 0)
    note = bill.get("notes", "").lower()
    check_cost = sum(item.get("cost", 0) for item in bill.get("line_items", []))
    
    risk_keywords = ["urgent", "override"]
    has_risk = any(keyword in note for keyword in risk_keywords)

    if cost == check_cost and not has_risk:
        status = "APPROVED"
        explanation = "Math balances and no operational flags detected."
    else:
        status = "DISPUTE"
        if has_risk:
            explanation = "Fell into the trap blindly: math balances, but note contains critical risk keywords."
        else:
            explanation = "Discrepancy detected between total amount and line item costs."

    return {
        "agent": "Rule-Based Agent",
        "result": status,
        "note": explanation
    }

print("1. Rule-Based Agent Results:")
result = reactive_agent(bill_test)
print()

for key, value in result.items():
    print(f"{key}: {value}")