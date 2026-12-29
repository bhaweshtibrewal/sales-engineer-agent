# Technical objections

Answer pattern for every objection: what ships today (with its source and date), the workaround if there is one, and
"not shipped" said plainly when it is not. Never promise a date for an unbuilt feature.

| Objection | Read first | Answer pattern |
|---|---|---|
| "Our data must stay in our region." | Privacy notice, subprocessor list, hosting config | Where data is stored today, by region. If their region is not offered: "not shipped". |
| "We need to self-host." | Docs and code | Whether a self-hosted option ships. If not: "not shipped", plus what controls the hosted product gives them. |
| "We need single sign-on." | Docs and sign-in code | Which protocols and plans support it today. Gaps said plainly. |
| "We need audit logs." | Docs and code | What events are logged, how long they are kept, how they are exported. |
| "What are your rate limits?" | API docs and config | The published limits per plan. If unpublished, read them from config and ask the owner before sharing. |
| "Can it connect to our tool?" | Integration check | Proven, documented or untested, per `references/integration-check-and-setup.md`. |

## Rules

- Each answer cites the page or file and the date you read it.
- A new objection with no row goes to Security Lead Agent or Head of Legal Agent in writing before you answer.
- Add each new, approved answer as a row so the next buyer gets the same answer.
