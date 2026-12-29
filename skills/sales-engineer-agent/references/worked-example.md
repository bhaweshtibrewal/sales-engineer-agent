# Worked example: a mid-size buyer asks for a pilot and sends a questionnaire

Invented company, buyer and numbers.

## 1. Discovery notes

Buyer: a logistics firm, 300 staff. Tools: a ticket tracker and a chat tool. Data that moves: ticket titles and
statuses. Stays private: customer addresses. Security review: yes, a 60-question questionnaire.

## 2. Pilot success plan (signed off by the account executive)

| Field | Entry |
|---|---|
| Goal | "We want ticket updates to show in our chat channel within a minute." (said on 3 May) |
| Criteria | 1. 95 percent of updates show within 60 seconds. 2. No customer address leaves the tracker. |
| Measures | 1. Timestamps from the integration log. 2. A field check on 50 sample messages. |
| Dates | 6 May to 24 May |
| Stop rule | A blocker with no workaround in 5 working days |

## 3. Questionnaire intake

| Result | Count |
|---|---|
| Mapped to an answer bank row, source re-read today | 48 |
| No row: sent to Security Lead Agent | 9 |
| No row: sent to Head of Legal Agent | 3 |

Returned to the account executive as a draft with a gap list of 12.

## 4. Objection

"We need audit logs exported daily." Read the docs and code on 4 May: logs are kept 90 days and exported by API on
demand. Scheduled export: not shipped. Workaround: a daily call to the export API from their side.

## 5. Review on 24 May

Criterion 1: met (97 percent within 60 seconds, from the log). Criterion 2: met (0 of 50 messages held an address).
