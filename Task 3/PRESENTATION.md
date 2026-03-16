# Task 3 Presentation

## Slide 1 - The Problem: Our Current Order Process Is a Bottleneck

### Current Manual Workflow

```text
Sales Rep
  |
  v
Shared Inbox receives PDF order
  |
  v
Ops team member manually reads PDF
  |
  +--> Check customer account in Salesforce
  |
  +--> Check inventory in Google Sheets
  |
  v
Decision: Account valid and stock available?
  |
  +--> Yes: Draft email to customer + email to warehouse
  |
  +--> No: Email sales rep for clarification
```

### Pain Points

- Work is fragmented across Email, Salesforce, and Google Sheets.
- Manual reading and re-keying create delays and avoidable errors.
- Exception handling depends on staff availability and inbox monitoring.
- A single missing field or stock issue can stall an order for hours.

### Business Framing

- Current turnaround is measured in hours, not minutes.
- Processing speed varies by queue volume and staff availability.
- The process is hard to scale during peak order periods.

---

## Slide 2 - The Solution: Introducing OrderBot

### Future Automated Workflow

```text
Shared Inbox
  |
  v
OrderBot detects new PDF order
  |
  v
Parse order details from PDF
  |
  +--> Query Salesforce for account status
  |
  +--> Query Google Sheets for inventory
  |
  v
Decision engine evaluates order
  |
  +--> Success path:
  |      Send confirmation to customer
  |      Send fulfillment email to warehouse
  |      Log outcome
  |
  +--> Exception path:
         Flag issue
         Email sales rep with reason
         Route to human review queue
```

### OrderBot Design

- **Goal:** Process standard hardware orders within 5 minutes at 99.5% accuracy.
- **Perception tools:** Inbox API, PDF parser, Salesforce API, Google Sheets API.
- **Planning:** Validate the order, choose a success or exception path, then execute it.
- **Action tools:** Email sender, Salesforce updater, inventory updater, audit logger.
- **Memory:** Track outcomes, common failure types, and repeat submission issues.

### Why Management Should Care

- Faster confirmations for customers.
- Consistent decision-making 24/7.
- Reduced manual workload for operations staff.

---

## Slide 3 - Business Impact & Recommended Next Steps

### Expected Business Impact

- Reduce order handling time from hours to under 5 minutes for standard cases.
- Improve accuracy by removing manual copy-paste checks across systems.
- Free operations staff to focus on exceptions and customer support.
- Improve customer satisfaction through faster updates and fulfillment handoff.

### Key Risks to Manage

- Incorrect PDF extraction on non-standard forms.
- API outages or stale inventory data.
- False approvals on edge cases without proper guardrails.

### Recommended Next Step

- Run a **read-only proof of concept** for 2 to 4 weeks.
- Scope:
  - Read inbox attachments
  - Parse orders
  - Check Salesforce and inventory
  - Produce a recommended decision without sending emails or changing records
- Success criteria:
  - 95%+ decision match with human operators
  - Clear exception categories
  - Measured time savings per order

### Recommendation

Approve a low-risk pilot, validate accuracy in read-only mode, then phase in automated actions for standard orders.
