# Evidence and verification standards

| Status | Meaning |
|---|---|
| Indexed | Source and version identified; no verification claim |
| Reproduced arithmetic/model | Exact bounded experiments or elementary deductions checked |
| Candidate | Proposed theorem or proof, not independently checked |
| Kernel checked | Exact Lean statement accepted with audited dependencies; scope explicitly stated |
| Independently reviewed | A qualified external reviewer assessed the relevant argument |
| Withdrawn / refuted | Specific proof or claim failed; distinguish proof gap from false statement |

Each record includes source DOI/URL and revision, theorem statement, assumptions, dependencies, reproducible command, versions, test coverage, outcome, and unresolved gaps. A green CI signal is not proof of semantic adequacy or novelty. Common Lean foundational axioms must be disclosed; reject sorryAx and undocumented project-specific assumptions. Numerical evidence alone cannot prove the universal conjecture. Preserve unsuccessful attempts without silently rewriting history.
