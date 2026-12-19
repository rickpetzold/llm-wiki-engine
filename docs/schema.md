---
type: descriptive
kind: schema
status: draft
created: 2026-12-03
tags: [knowledge-management, metadata, rick-wiki]
---

# Knowledge Metadata Schema

Every document gets a small core. Each document type adds one lifecycle extension, because types age differently: rules rot, facts drift, decisions get replaced, events never change.

```mermaid
classDiagram
    direction TB

    class Document {
        <<core: every document>>
        type: normative / decision / descriptive / event / external
        kind: free text, e.g. SOP, RFC, postmortem
        owner: accountable now
        created_by: the author
        created_at
        status: draft / active / archived
        visibility: who may read it
        scope: link to one Scope
        canonical_link: where the original lives
    }

    class Normative {
        <<how things should be done, rots silently>>
        review_by: date
        approved_by
        applies_to: roles, systems
    }

    class Decision {
        <<what was chosen or promised, gets replaced>>
        supersedes: link to older record
        decided_by_on
        outcome: proposal led to decision, or rejected
    }

    class Descriptive {
        <<how things are, drifts from reality>>
        last_verified: date
        verified_by
        describes: system, customer, team
    }

    class Event {
        <<what happened, immutable>>
        occurred_at
        participants
        follow_ups: action items, tickets
    }

    class External {
        <<not authored here, points elsewhere>>
        source_system_and_link
        retrieved_at
        extracted_into: decision or wiki page it fed
    }

    class Scope {
        <<registry: one note per team, project or product>>
        name
        scope_type: team / project / product
        owner
        end_date: projects only
        status: active / closed
    }

    Document "many" --> "1" Scope : belongs to

    Document <|-- Normative
    Document <|-- Decision
    Document <|-- Descriptive
    Document <|-- Event
    Document <|-- External

    note for Normative "SOPs, runbooks, policies, standards, templates, playbooks"
    note for Decision "Decision records, RFCs, design docs, specs, roadmaps, OKRs, contracts, SLAs"
    note for Descriptive "Wiki, system and API docs, ownership directory, glossary, FAQs, customer profiles"
    note for Event "Meeting notes, postmortems, status updates, changelogs, retros, experiments, customer calls"
    note for External "Slack, email, tickets, research, vendor docs, regulations, CRM, HR, finance"
```

## Decided

- `type` is the lifecycle group: normative, decision, descriptive, event, external
- `kind` is free text
- `status` is draft, active, archived
- `owner` and `created_by` are separate fields
- `scope` is a link to a Scope note, not free text: one note per team, project or product, kept in `Scopes/`
- Which documents belong to a scope is computed from those links, never listed by hand
- Closeout: when a project's `end_date` passes, each of its active documents is either promoted to a team or product scope, or archived

## Open questions

Current guesses in italics.

- Who may mark a decision superseded: its owner, or anyone? *Anyone proposes, the owner confirms.*
- What happens when a review date passes? *Owner gets pinged; after 30 days, search demotes the doc.*
- Which fields may the LLM fill, and which must a human set? *LLM drafts type, scope and links; humans set owner and status.*
- Do decisions need more statuses (proposed, rejected, superseded)? *No: keep three, the supersedes link marks a replaced decision.*
