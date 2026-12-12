# Curation and validation method

Awesome Nepal Dev is a human-curated directory. `scripts/validate_directory.py` checks selected README headings and parses ordinary Markdown links. It does not establish that a resource is safe, maintained, Nepal-related, open source, reachable, or high quality.

```mermaid
flowchart LR
  S[Candidate resource] --> E[Check source and relevance]
  E --> L[Record category and description]
  L --> U[Add canonical link]
  U --> V[Local structure and link syntax validator]
  V --> H[Human review and ongoing corrections]
```

## Entry review

For each addition, prefer the project’s canonical URL and a concise factual description. Record license only when the project states one. Distinguish a Nepal-based project from a resource that is simply useful to developers in Nepal. Do not infer affiliation, endorsement, or current maintenance from inclusion in this list.

The script catches placeholders, duplicate URLs, missing local files, and several formatting issues. It explicitly does not test external website availability. Review redirects and dead links periodically and remove entries only with a clear reason recorded in contribution history.
