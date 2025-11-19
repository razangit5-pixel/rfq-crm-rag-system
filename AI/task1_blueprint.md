# Task 1 — RFQ → CRM Automation (Zapier/Make blueprint)

## Goal
Capture incoming RFQ emails, extract structured fields, save to Google Sheets, upload attachments to Drive, create Opportunity in CRM (mock), send auto-reply (EN/AR), and post an internal Slack/Teams alert.

## Trigger
- New Email in shared inbox (Gmail/O365) where subject contains `RFQ` or body contains `request quote`.

## Steps (Zapier example)
1. **Trigger**: Gmail — New Email Matching Search (`subject:RFQ OR "request quote"`).
2. **Parser**: Use Email Parser by Zapier (or Formatter) to extract fields: client name, email, phone, item lines (sku + qty), delivery terms, attachments.
3. **(Optional LLM)**: If extraction is messy, send email body to a small webhook that runs an LLM to return JSON.
4. **Google Sheets**: Create Spreadsheet Row. Use columns:
   `Date, RFQ_ID, Source, Subject, Client Name, Contact Email, Contact Phone, SKU, Description, Qty, Delivery Terms, Drive Folder URL, CRM Opportunity ID, Status`
5. **Google Drive**: Create folder `RFQs/YYYY-MM-DD - <Client Name>` and upload attachments.
6. **CRM**: Create Opportunity (Salesforce Create Record). If unavailable, send a POST to internal mock endpoint which appends to `mocks/crm_mock.json`.
7. **Auto Reply**: Send email to client in detected language. Use templates `mocks/auto_reply_en.txt` and `mocks/auto_reply_ar.txt`.
8. **Slack**: Post message to `#sales-rfqs` with basic summary + link to Google Sheet row.
9. **Error handling**: If parsing fails, append entry to `RFQ Errors` sheet and message `#sales-ops`.
