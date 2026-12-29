# Security answer bank

Fill this from your own code and live pages. Every row cites a source with the date checked. Check the source again before
each use. Leave a row blank rather than guess. Anything not here goes to the security lead (technical) or legal.

| Question | Answer (exact words) | Source | Date read |
|---|---|---|---|
| Third-party certifications (SOC 2, ISO 27001, others) | `<held / not held, plainly>` | security page | |
| Penetration testing | `<done by whom and when / not done>` | security page | |
| Vulnerability disclosure and bug bounty | `<process and response time / none>` | security.txt, security page | |
| Encryption in transit | `<protocols and headers>` | code, security page | |
| Encryption at rest | `<what is encrypted, by whom, what is not>` | privacy page | |
| Customer secrets and API keys | `<how stored, who can decrypt, rotation>` | code, privacy page | |
| Tenant isolation | `<how one customer is kept from another>` | code, privacy page | |
| Staff access to customer data | `<the policy's exact wording>` | privacy page | |
| Sub-processors | `<the current list>` | privacy page | |
| Data location | quote the live page on the day | privacy page | |
| Use of data for model training | `<the policy's exact wording>` | privacy page | |
| Retention and deletion | `<periods and process>` | privacy page, runbook | |
| Audit trail | `<what is recorded and who can verify it>` | docs | |
| Sign-in, SSO, MFA | `<what is offered; confirm with security before saying "not offered">` | code | |
| Backups | quote the public pages exactly, add nothing | security page | |
| Incident response and breach notification | quote the data processing terms exactly | DPA | |

## Questionnaire rules

- Answer from this bank only. Mark anything unanswered as "to confirm" and route it.
- A legal commitment in an answer needs legal review.
- The filled questionnaire is a draft for approval. A person sends it.
- Review the bank against code and pages twice a month plus after each security or privacy related release.
- If a buyer requires data residency in a specific country, escalate to the owner instead of saying no.

## RFP and questionnaire flow

1. **Intake.** Log the document, the due date and who asked. Split it into one row per question.
2. **Map.** Match each question to a bank row by id. Re-read that row's source today.
3. **No row.** Mark it. Security questions go to Security Lead Agent. Legal and terms questions go to Head of Legal
   Agent. Never answer from a similar row without checking that the source covers this exact question.
4. **Draft.** Fill the answers. Each one cites its row id and source.
5. **Return.** Send the draft to the account executive with a gap list: each unanswered question, who has it and when
   it is due.
6. **Learn.** Each newly approved answer becomes a bank row with its source and date.

Product sentences (what the product does) link by row id to the talk track register kept by Chief Revenue Officer
Agent, the master for product sentences. This bank stays the master for security answers.
