Gridline Utilities - Multi-Agent Invoice Automation System
Welcome to the **Gridline Utilities** Invoice Automation repository. We provide cutting-edge automation solutions for energy and oil companies, replacing manual, time-consuming, and resource-heavy invoice processing with an intelligent, multi-agent architecture.
## Overview & Business Context
Energy and oil utilities process thousands of complex, highly variable invoices daily. Manual processing creates massive operational bottlenecks, high overhead costs, and compliance risks. **Gridline Utilities** automates this workflow using a specialized 4-Agent architecture designed to parse, validate, route, and resolve complex utility bills autonomously.
##  Benchmark Test Case (bill_test)
To understand how our 4-agent ecosystem handles real-world complexity, consider the following representative utility bill payload passing through our ingestion pipeline:
```python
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

```
##  The 4-Agent Architecture in Action
Here is how each agent processes the specific components of bill_test:
### 1. Rule-Based Agent
 * **How it works:** Operates on strict, deterministic logic, matching line items ($800 + $650 = $1450 total) and checking account whitelist status.
 * **Problem Encountered:** While math checks out, it detects a non-standard *Retroactive Surcharge Adjustment* ($650) which falls outside standard fixed-rate pricing rules, causing a compliance flag.
 * **Impact on Bill:** Prevents automatic payout and routes the bill forward for deep investigation instead of rejecting it blindly.
### 2. Routing Agent
 * **How it works:** Inspects account metadata (G-9021) and invoice type patterns using natural language parsing.
 * **Problem Encountered:** Standard accounts payable routing cannot handle operational irregularities or maintenance notes.
 * **Impact on Bill:** Dynamically routes the invoice away from standard AP to the **Energy Operations & Compliance Department**.
### 3. Constrained ReAct Agent
 * **How it works:** Executes a structured reasoning loop constrained by database toolsets to query historical consumption for account G-9021 and verify contract pricing terms.
 * **Problem Encountered:** Confirmed the $650 surcharge alignment with historical thresholds, but hit a roadblock due to the text regarding an "emergency meter bypass," which sits outside its rigid financial tools.
 * **Impact on Bill:** Validates financial data integrity while isolating the qualitative exception requiring contextual reasoning.
### 4. Unconstrained Agent
 * **How it works:** A high-reasoning agent capable of synthesizing unstructured narratives, maintenance logs, and anomalous billing notes.
 * **Problem Encountered:** Deals with the ambiguous text: *"Client requested emergency meter bypass for maintenance."*
 * **Impact on Bill:** Correlates the 4,200 kWh consumption with the emergency meter bypass note, validating that the retroactive adjustment accounts for unmetered energy during maintenance, producing a final resolution recommendation for management.
##  Business Value & Impact
 * **Automated Exception Handling:** Eliminates manual triage by intelligently isolating edge cases.
 * **Reduced Processing Cycle:** Cuts invoice audit times from weeks to minutes.
 * **Audit Readiness:** Complete traceability from raw ingestion to final multi-agent consensus.