# The GOVENANT Standard — Part 13: Governance as a Service

> The operating model for delivering this standard to others: **AI autonomous governance as a
> service** — for every company (or person) that needs AI to genuinely do work it can trust,
> price, and defend. The product is not agents; agents are commodities. The product is the
> governed organization: earned, bounded, covered, provable autonomy — plus the audit that proves
> it stays that way.

---

## 13.1 What is actually being sold

| Layer | Deliverable | Buyer's mental model |
|---|---|---|
| **The audit** | A Part-9 compliance audit of the client's existing AI program (or vendor claims), with the scorecard, money query, coverage query, and gap register. | "An inspection report on the AI we already have — is it doing anything real?" |
| **The substrate install** | The Part-12 conversion: ledger, gates, constitution, roster, monitors — on the client's product or on the platform's multi-tenant instance. | "Payroll + HR + compliance infrastructure for AI employees." |
| **The staffed org** | Roles occupied and running: charters, rosters, duties delivering against a scorecard, with standups the client reads. | "A department I hired, with a manager I can call." |
| **The operating rhythm** | Ongoing: daily standups, weekly reviews, quarterly rocks, re-audits, calibration reports, trust receipts. | "Ongoing assurance — the org keeps earning its autonomy." |

The pitch compresses to one sentence: *"For the cost of two employees, a governed organization
across all N of your environments — where every AI worker has a job description, a calendar, a
boss, an audit trail, and a measurable hit-rate — and you can lock any decision, any time."*

## 13.2 The engagement model — Audit → Install → Staff → Operate

```mermaid
flowchart LR
    A["1 · AUDIT (1-2 wks)\nPart 9 against their\nsystem or vendor claims\n→ scorecard + gap register"]
    --> B["2 · INSTALL (2-6 wks)\nPart 12 build order\nsubstrate on their stack\nor tenant on the platform"]
    --> C["3 · STAFF (1-2 wks)\ncharters + rosters drafted\nfrom THEIR docs, human-\napproved, gates live"]
    --> D["4 · OPERATE (ongoing)\nrhythm + monitors + re-audits\ncalibration + trust receipts\nautonomy earned tier by tier"]
    D -->|"quarterly re-audit"| A
```

- **The audit is the wedge.** It is fast, self-contained, priced independently, and produces
  value even for a no-sale ("here is what your AI program performs rather than does"). It also
  runs against *vendor* systems a client is evaluating — governance due diligence.
- **Staffing is a conversation, not a config file** (§13.4). This step is where the client's
  organization becomes the AI organization.
- **Operate is the recurring revenue** and where the standard's mechanisms *are* the service:
  standups, coverage boards, trust receipts, and re-audits are the deliverables the client sees
  every week.

## 13.3 Certification — making the maturity ladder a market signal

The audit instrument supports a certification scheme; publish the levels and hold your own
products to them first:

| Certificate | Requirement | Renewal |
|---|---|---|
| **GOVENANT-1 · Logged** | P4 ≥ L1; full action coverage; cost attribution live. | Annual |
| **GOVENANT-2 · Gated** | Load-bearing pillars ≥ L2; AP-1..7 probes survived. | Annual |
| **GOVENANT-3 · Delivered + Covered** | ALIVE and COVERED; motion-vs-delivery and coverage surfaces operator-visible; AP-8/9 survived. | Quarterly |
| **GOVENANT-4 · Earned** | Promotion/demotion live; calibration feeding back; pinned set verified. | Quarterly |

Two rules keep certification honest: **the verdict is the MIN of the load-bearing pillars** (no
averaging away a dead gate), and **every certificate cites its probe log** — a claim that never
survived a refutation attempt is not certified, it is asserted. The "what to claim publicly"
section of every audit report (§9.5) is the marketing department's allowed-claims list; this is
what protects the brand from its own slides.

## 13.4 Onboarding — from documents to a working org

The client-facing sequence (each step maps to a standard mechanism):

1. **Feed the org your docs** ([Part 2 §2.5](02-ROLE-CONTRACT.md)): specs, RFPs, runbooks, decks →
   extracted → knowledge fabric → context packs bound to roles. The client's institutional
   knowledge becomes the org's baseline context on day one.
2. **Meet your org chart:** roles proposed from a domain template (Part 12 §12.5) + their docs;
   the client renames, adds, and reassigns — customer-defined roles are first-class.
3. **Approve the job descriptions** ([Part 3 §3.7](03-DUTY-ROSTER.md)): LLM-drafted duty rosters
   per role — *"here is your AI CMO's proposed week; what would you change?"* This is the
   onboarding interview, and every edit locks as `source='human'`. The client leaves this step
   already understanding the governance model, because it looks like managing people.
4. **Set the constitution:** budgets, caps, pinned actions reviewed, autonomy modes (everything
   starts Tier 2), locked keys.
5. **Go-live gates:** the readiness audit (KB present, flags explicit, monitors on, events
   flowing) — go-live is a checklist the substrate verifies, not a vibe.
6. **First standup within 24h.** The client reads plan-vs-actual for their new org the next
   morning. Time-to-first-standup is the activation metric.

## 13.5 Multi-tenancy — one template, many businesses (the moat)

- The same governed role **code** runs every client; all behavioral difference is data (config,
  knowledge, prompts, grants, rosters, trust, budgets). A tenant is an **instance of the org
  template** — spawning one requires zero code (audited under P11).
- Isolation is structural: scope derived server-side from credentials, never client input;
  per-scope metering feeds billing.
- **The cross-tenant learning surface is the compounding asset:** the same role running in N
  markets is a natural experiment single-product tools cannot copy — which cadences, policies,
  and rosters generalize. Cross-tenant learnings flow as *proposed* defaults (through approval
  tiers), never silent behavior changes: one client's lesson must not mutate another client's org
  without governance.
- **Billing units that map to the model:** per-tenant platform fee + per-role staffing + metered
  usage (every token is already attributed by scope × role × model — the cost ledger *is* the
  invoice detail). Project scope supports per-repo/per-matter pricing. Expenses bill back cleanly
  because attribution is substrate, not spreadsheet.

## 13.6 The service's own org runs on the standard

Governance-as-a-service is credible only if the provider's delivery org is itself OCMAS-governed —
auditors, installers, and operators (human and AI) with charters, rosters, and trust receipts:

- **Every client engagement is a tenant** on the provider's own platform: the audit is a duty, the
  report is a verified outcome, the re-audit cadence is a cron duty with a conductor.
- **The audit instrument is dogfood:** run it on the reference implementation on a schedule and
  publish the verdicts internally (the reference audits — including the unflattering ones — are
  the strongest sales artifact the service has: *we found our own theater and built the instrument
  that catches it*).
- **Human staff appear in the org chart too** — occupants of roles with duties (review the
  standup, decide the approvals, run the client call), so coverage math includes the humans and
  "who was supposed to catch this?" always has an answer.

## 13.7 What to claim — and what never to claim

**Do say** (each backed by a named mechanism):
- "An organization-centered multi-agent system with a **constitutional governance layer** — all
  coordination through a shared, fully-auditable append-only record."
- "**Separation of powers enforced in code** — an agent literally cannot act outside its charter;
  out-of-charter actions convert into requests."
- "**Every role has a job description and a calendar** — full coverage, plan-vs-actual, every day.
  Silence is detectable per-duty." *(Law 3 — the claim buyers understand instantly.)*
- "A **self-grading decision ledger** — every autonomous decision predicts an effect, is measured
  against reality, and the system knows its own hit-rate."
- "**Delivery contracts** — 'done' means a verified outcome row exists; we measure delivery, not
  activity."
- "**Earned autonomy** — granted per task on evidence, revocable on one breach, with regulated
  actions pinned at approval forever."
- "**Human-overridable control plane** — any human edit permanently locks the machine out of that
  knob; the human steers and is never a bottleneck."

**Never say:** "consciousness," "self-healing," "life-like agents," "autonomous self-improvement,"
or any claim your latest audit report maps to CANNOT-CLAIM. Anyone who reads the code — or runs
the instrument you hand them — will discount everything else. The claims map (§9.5) exists so
that marketing and reality are the same document.

## 13.8 The Covenant — stewardship commitments, held as substrate facts

> A trust product's operator must be able to prove its own commitments the same way it proves its
> tenants' work: as ledgered, auditable facts — never as marketing copy. These commitments are
> made deliberately **while the platform is small** (covenanted 2026-07-14, the day after the
> first ALIVE verdict, at one brand of eight), and locked so they survive the day they become
> expensive. A commitment that only holds while it costs nothing is not a commitment; it is a
> forecast.

### C1 · The standard stays open — forever

The specification (Parts 0–16), the audit instrument, and the anti-pattern taxonomy are public
and free, permanently. Certification *marks* may be commercial; the *method* never is. Anyone —
including competitors — may implement the standard, run the instrument, and publish results. The
spec is the gift; the operation is the business.

### C2 · The access tier — a covenanted floor, not a discretionary program

A minimum fraction of active tenants — **the covenant ratio, ≥ 10%** — is served at cost or free
for organizations serving people who could never buy this: nonprofits, schools, community and aid
organizations, ministries, and under-resourced regions. Held as substrate, per the standard's own
rules:

- The ratio lives in the provider's own constitution as `covenant.access_tenant_ratio`,
  `source='human'`, **locked** — the same sticky lock sold to customers, applied to the seller.
- Access tenants are tagged in the substrate; the achieved ratio is **computed and surfaced**
  beside the coverage ratios, on the same boards.
- Every re-audit of the provider checks the covenant exactly as it checks coverage: an
  **uncomputed or unmet ratio is a failed pillar** — no averaging it away.
- Access tenants receive the full substrate — gates, ledger, roster, standup — never a degraded
  tier. The multiplication is the point: one governed org template, freely instanced across the
  organizations that carry the most human weight per dollar.

### C3 · Human sovereignty is non-negotiable doctrine

The constitution plane — the five powers, sticky locks, provenance, the human's permanent
precedence over any machine writer — MUST NOT be removed, weakened, or made subordinate to any
machine authority in any conforming implementation, at any autonomy tier, for any customer, at
any price. There is no enterprise negotiation, no roadmap item, and no future version of this
standard in which the machine outranks the human. Certification verifies this invariant at every
level; a system that fails it fails entirely, whatever else it scores.

### C4 · The witness rule

The claims discipline (§13.7) applies to the covenant itself. Stewardship is reported like
delivery: ledgered facts with IDs, never sentiment. The access-tier tenants appear in the same
standups and coverage boards as paying tenants; their outcomes are verified by the same
assertions; and no public claim is made about the covenant that the substrate cannot back on
query — including the ratio, which is not cited until it is computed and surfaced.

## 13.9 Roadmap for the service (open build items)

1. **The instrument as a product:** package Parts 9–10 + the prompt as a runnable audit kit
   (bring-your-own-repo), with the report as the deliverable. Lowest-friction entry; already
   proven portable across repos.
2. **Roster studio:** the charter→roster generation + review UX of §13.4 step 3 as a standalone
   onboarding tool — the most legible demo of the whole standard.
3. **Certification registry:** published certificates + probe logs per certified product/version.
4. **Template marketplace:** domain org templates (GTM, engineering, legal, healthcare-compliant
   variants) — charters, rosters, lenses, lever sets, pinned lists — installable per tenant.
5. **The buyer's rollup:** the cross-project exec dashboard ([Part 11 §11.7](11-UI-SURFACES.md))
   as the enterprise landing surface — compliance, delivery, cost across every environment.
