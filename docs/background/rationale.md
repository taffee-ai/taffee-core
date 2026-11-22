# Taffee — Why Enterprise AI Needs an Open Core

**Business Rationale and Market Evidence**\
**Working draft — October 2026**

------------------------------------------------------------------------

## Executive Summary

Enterprise AI has moved beyond experimentation. Organizations are
spending heavily on generative AI, deploying agents into real workflows,
and expecting AI to become part of how work is executed. But the
operating foundation underneath enterprise AI remains immature.

The central problem is no longer simply access to capable models.
Enterprises increasingly struggle with five foundational issues:

1.  **Trusted Shared Context** --- AI systems do not have a consistent,
    evidence-backed understanding of the enterprise.
2.  **Optimized Token Economics** --- each developer, team, application,
    and agent repeatedly reconstructs context, creating duplicated
    engineering work and inference cost.
3.  **Dependable AI Capabilities** --- models, tools, and agents
    proliferate faster than enterprises can discover, evaluate, qualify,
    reuse, and govern them.
4.  **Governed Agency** --- as AI moves from answering questions to
    taking actions, enterprises need identity, delegated authority,
    policy, risk, cost, and accountability to follow the action.
5.  **Intent to Verified Outcomes** --- enterprises need to turn human
    or agent intent into durable, governed execution whose business
    outcome can be verified, with automated judgment and human
    intervention where appropriate.

These are related problems. Solving any one in isolation leaves the
enterprise with another AI silo. Together they define the need for a
shared enterprise AI operating foundation.

**Why an Enterprise AI Open Core?** This operating foundation touches
enterprise data, identity, policy, and consequential actions. Organizations
need to inspect those boundaries, run sensitive components in their own
environment, and connect the models, frameworks, data stores, and policy
engines they already use. Open contracts and a runnable, self-hostable
basic workflow make the foundation reusable across teams and extensible
by others without making each adopter rebuild the integration. The
business evidence below establishes the need for shared infrastructure;
open core is Taffee's proposed way to deliver it, not a demand claim
proven by those market figures.

**Taffee's proposed response** is a connected operating loop:
systems of record → evidence-backed context → qualified capabilities →
governed execution → verified outcomes → evidence returned to context.
The five items above are business problems, not five separate products.
Four product pillars implement the loop: Context, Capabilities & Tools,
Governance & Security, and Orchestration & Runtime. AI economics and the evidence
chain cut across all four. The first release focuses on evidence-backed
organizational context; the full open-core loop is the product target.
Taffee's commercial thesis is to operate that foundation continuously
at enterprise scale.

------------------------------------------------------------------------

# 1. Why This Matters Now

Enterprise AI investment is accelerating faster than enterprise
operating models are adapting.

Menlo Ventures estimates that enterprise spending on using AI reached an
annualized **$176.8 billion as of September 2026**, up 5.4× from **$33
billion in 2025** and $8.5 billion in 2024, with $99.5 billion going to
infrastructure and $77.3 billion to applications. Menlo restated its
earlier years to match its 2026 categories. [19] Its 2025 survey found
that **76% of enterprise AI solutions were purchased rather than built
internally**. [1]

![Enterprise spending on using AI rose from $8.5 billion in 2024 to $33 billion in 2025 and an annualized $176.8 billion as of September 2026.](../images/rationale-spend-growth.svg)

At the same time, agent adoption is moving rapidly toward production.
Microsoft's 2025 Work Trend Index found that **81% of leaders expected
agents to be moderately or extensively integrated into their AI strategy
within 12--18 months**. [2] By September 2026, KPMG reported that
**62% of surveyed organizations were actively building, testing, or
deploying AI agents**, and **25% were developing or deploying
multi-agent systems**. [3]

In banking, the share of leaders whose agents had reached deployment rose from
**39% to 49% in a single quarter**, while the share still piloting fell from
51% to 26%. [16]

![All industries: building, testing or deploying agents rose from 53% to 62%; multi-agent systems from 6% to 25%. Banking: agents in deployment rose from 39% to 49%; agents in pilot fell from 51% to 26%.](../images/rationale-agents-production.svg)

The difficulty is no longer demonstrating that AI can do useful work.
The difficulty is making that work reliable, economical, governed,
reusable, and operational at enterprise scale.

Gartner reported in 2026 that at least **50% of generative-AI projects
had been abandoned after proof of concept**, citing poor data quality,
inadequate risk controls, escalating costs, or unclear business value.
[4] Gartner separately predicts that **more than 40% of agentic-AI
projects will be canceled by the end of 2027** for reasons including
escalating costs, unclear business value, and inadequate risk controls.
[5]

This creates the central enterprise AI gap:

> **Model capability is advancing faster than the enterprise
> infrastructure required to make that capability dependable.**

The five business problems below describe that infrastructure gap.

------------------------------------------------------------------------

# 2. Business Problem One --- Trusted Shared Context

## The problem

Enterprise knowledge is fragmented across systems that describe
different aspects of reality:

-   source repositories describe implementation;
-   cloud and infrastructure systems describe deployed resources;
-   telemetry describes observed runtime behavior;
-   service catalogs describe declared ownership;
-   tickets and incidents describe operational history;
-   architecture documents describe design intent;
-   identity and policy systems describe authority;
-   human communication contains decisions and rationale.

An AI system operating from only one of these sources sees an incomplete
enterprise.

The deeper problem is epistemic: enterprise AI frequently has no
consistent mechanism to distinguish:

-   **verified facts** backed by authoritative evidence;
-   **observations** reported by a particular source;
-   **claims** made by a person, document, or system;
-   **inferences** produced by an AI or correlation process.

Different agents can therefore retrieve different information, use
different revisions, infer different relationships, and construct
different versions of organizational reality.

## Why enterprises are struggling

Gartner reported that **63% of organizations either do not have, or are
unsure whether they have, the right data-management practices for AI**.
Gartner predicts that through 2026 organizations will abandon **60% of
AI projects unsupported by AI-ready data**. [6]

Deloitte found that **data-related issues caused 55% of surveyed
organizations to avoid certain generative-AI use cases**. In response,
75% were increasing technology investment around data management. [7]

KPMG's Q1 2025 survey of large U.S. enterprises found that **64% of
leaders identified organizational data quality as a major challenge to
their GenAI strategy**, second only to risk management. [8]

In KPMG's Q3 2026 banking survey, **80% of leaders named data readiness and
access as the top challenge to deploying AI agents**, up from 63% the quarter
before. [16]

IBM's 2025 CEO study found that **72% of CEOs viewed proprietary
enterprise data as key to unlocking generative-AI value**, while **68%
identified integrated enterprise-wide data architecture as critical for
cross-functional collaboration**. At the same time, **50% said rapid
investment had resulted in disconnected technology inside their
organizations**. [9]

When each AI solution builds its own path to enterprise data, with its own
ingestion, indexing, retrieval and copies, the same pipeline can be built
many times over, and its total cost is hard to see. In a 2026 survey of 396
organizations, **52% included data platforms in their AI cost reporting,
36% included agentic workloads, and 11% could forecast AI spend within
±10%**. [17] In a separate 2026 survey of 1,900 IT leaders, **94% were
concerned about AI sprawl, while 12% used a centralized platform to manage
it**. [18]

These findings point to a problem larger than document search or RAG.

The enterprise needs a shared representation of what it knows, how it
knows it, when that evidence was observed, where it originated, and how
strongly it should be trusted.

## Business consequence

Without shared trusted context:

-   agents repeatedly rediscover the same information;
-   different agents operate from inconsistent versions of reality;
-   stale information can silently influence decisions;
-   conflicting enterprise records are hidden rather than reconciled;
-   answers are difficult to trace to evidence;
-   handoffs between humans and agents lose context;
-   AI-generated conclusions can be mistaken for source facts;
-   the same context pipeline may be rebuilt for each solution, with no
    clear view of its total cost.

## Enterprise requirement

> **Build organizational context once, preserve its evidence and
> uncertainty, make its cost visible, and make it reusable by every
> authorized AI consumer.**

Trusted context should therefore distinguish source evidence from
derived knowledge and preserve provenance, version, freshness, lineage,
and confidence.

------------------------------------------------------------------------

# 3. Business Problem Two --- Optimized Token Economics

## The problem

Most enterprise AI applications independently solve the same
context-engineering problem.

A developer building an agent typically has to determine:

-   which systems to search;
-   how to retrieve relevant information;
-   how to chunk it;
-   what to embed;
-   how to combine semantic and deterministic retrieval;
-   how much information to send to a model;
-   how to summarize prior results;
-   what to cache;
-   how to handle stale context;
-   how to fit within model context windows;
-   how to preserve context across agents and workflow stages.

Another team then solves essentially the same problem again.

And another agent repeats the retrieval and inference again at runtime.

The result is both an **engineering-efficiency problem** and an **AI
unit-economics problem**.

### Current pattern

``` text
Developer A → retrieve → assemble → tokenize → infer
Developer B → retrieve → assemble → tokenize → infer
Agent A     → retrieve → assemble → tokenize → infer
Agent B     → retrieve → assemble → tokenize → infer
Team X      → build another context pipeline
Team Y      → build another context pipeline
```

The enterprise repeatedly pays to rediscover and reconstruct knowledge
it already possesses.

## Why enterprises are struggling

The rapid increase in enterprise AI spending makes inference economics
increasingly material. Menlo Ventures estimates that foundation models
and inference account for **$94.2 billion** of enterprise spending on
using AI as of September 2026, more than half of the total and up 7.5×
from $12.5 billion in 2025. [19]

By Q3 2026, KPMG found that enterprise AI programs were explicitly
introducing financial controls: **74% of surveyed leaders required cost
reviews during AI project approval, 43% enforced token or compute usage
budgets, and 70% used real-time monitoring dashboards to assess
performance**. [3]

![74% require cost reviews in AI project approval, 70% use real-time monitoring dashboards, 43% enforce token or compute budgets.](../images/rationale-spend-controls.svg)

Gartner's forecast that more than 40% of agentic-AI projects will be
canceled by the end of 2027 explicitly includes **escalating costs**
among the drivers. [5]

There is not yet a credible industry-wide measurement of how much
enterprise token consumption is caused specifically by duplicated
context discovery and reconstruction. That should not be invented. It
is, however, directly measurable within an enterprise and should be
treated as a core platform KPI.

## Business consequence

Without shared context infrastructure:

-   teams duplicate retrieval engineering;
-   the same source material is repeatedly parsed and embedded;
-   agents repeatedly spend tokens rediscovering organizational
    structure;
-   larger prompts are used as a substitute for better context
    selection;
-   every application independently manages context-window constraints;
-   cost optimization occurs application by application instead of
    across the enterprise;
-   context quality varies by team.

The economic problem grows with agentic systems because one user request
can produce multiple model calls, tool calls, agent delegations,
retries, and verification steps.

## Enterprise requirement

> **Context engineering should become shared enterprise infrastructure
> rather than an implementation burden placed on every developer, team,
> and agent.**

The goal is not simply to minimize tokens.

The goal is to provide the **minimum sufficient trusted context** for
each decision and maximize useful work per unit of inference.

Useful measurements should eventually include:

-   context tokens per completed task;
-   repeated retrieval avoided;
-   embedding reuse;
-   cached tool/context results reused;
-   total inference cost per verified outcome;
-   context precision and recall;
-   task success versus context size;
-   cost of context assembly versus value of the resulting task.

------------------------------------------------------------------------

# 4. Business Problem Three --- Dependable AI Capabilities

## The problem

Enterprises are rapidly accumulating a new capability estate:

-   foundation models;
-   specialized models;
-   tools;
-   APIs;
-   MCP servers;
-   agents;
-   prompts;
-   skills;
-   workflows;
-   connectors.

But most organizations do not yet have a consistent answer to basic
operational questions:

-   Does this capability already exist?
-   Who owns it?
-   Which version is current?
-   What is it designed to do?
-   Has it been evaluated?
-   Against which scenarios?
-   Is it safe for this environment?
-   What permissions does it require?
-   How much does it cost?
-   Is it approved?
-   Can another agent discover and reuse it?
-   Has its behavior changed since qualification?

Discovery alone does not solve the problem.

A tool being available through MCP does not establish that it works
correctly. A model being available through an API does not establish
that it is suitable for a particular class of enterprise work. An agent
producing a plausible answer does not establish dependable execution.

The same gap affects teams developing new models. They need a consistent
way to prepare and version data, compare an existing model with a new or
adapted one, test it against shared criteria, obtain required approvals,
and deploy or roll it back with evidence. Without that path, reuse is
hard to assess and each team rebuilds its own release process.

## Why enterprises are struggling

AI adoption is moving faster than enterprise standardization.

Menlo Ventures found that **76% of enterprise AI solutions were
purchased rather than internally built**, meaning enterprises must
increasingly coordinate both internally created and externally supplied
AI capabilities. [1]

![76% of enterprise AI solutions were purchased and 24% built internally.](../images/rationale-bought-vs-built.svg)

KPMG reported in Q1 2025 that **67% of organizations intended to
purchase pre-built AI agent solutions**, while another **27% expected to
combine internally built and purchased solutions**. [8]

This creates a heterogeneous capability environment by default.

At the same time, Deloitte found that organizational scaling remains
difficult: in its January 2025 State of Generative AI survey, **more
than two-thirds of respondents expected 30% or fewer of their GenAI
experiments to be fully scaled during the following three to six
months**. [10]

The challenge is therefore shifting from *can we build an AI
capability?* to:

> **Can the enterprise discover, trust, reuse, operate, and continuously
> evaluate that capability?**

## Business consequence

Without capability management:

-   teams independently create equivalent tools and agents;
-   useful capabilities remain hidden inside individual projects;
-   evaluations are inconsistent or nonexistent;
-   capability ownership is unclear;
-   versions drift;
-   vulnerabilities or regressions can remain in circulation;
-   agents cannot reliably determine which capability to select;
-   enterprises accumulate an unmanageable collection of AI components.

## Enterprise requirement

> **Models, tools, and agents must become discoverable, evaluated,
> qualified, versioned, reusable enterprise capabilities. Teams must
> also be able to prepare data consistently and move new or adapted
> models through testing, approval, deployment, and monitoring.**

A capability should have an explicit lifecycle:

``` text
Discover / Create
        ↓
Register
        ↓
Validate
        ↓
Evaluate
        ↓
Security Test
        ↓
Qualify
        ↓
Publish
        ↓
Use
        ↓
Observe
        ↓
Re-evaluate / Revoke
```

The enterprise should increasingly be able to **reuse before
rebuilding**.

The operating foundation should connect to existing data and model
development tools while applying common data lineage, evaluation,
governance, and release evidence. The need is for a dependable path from
discovery through production, not a requirement to build every model
inside Taffee.

------------------------------------------------------------------------

# 5. Business Problem Four --- Governed Agency

## The problem

Enterprise AI is moving from generating information to taking action.

That changes the security problem fundamentally.

Traditional enterprise authorization generally reasons about a user,
application, service, and resource.

Agentic systems can create chains such as:

``` text
Human
  ↓
AI Harness
  ↓
Agent A
  ↓
Agent B
  ↓
Tool
  ↓
Enterprise Resource
```

At every stage the enterprise must know:

-   who initiated the activity;
-   on whose behalf the current actor is operating;
-   what intent was authorized;
-   which authority was delegated;
-   what data can be retrieved;
-   which model can receive that data;
-   which tools may be invoked;
-   which resources may be changed;
-   how much money may be spent;
-   what risk level is acceptable;
-   when human approval is required;
-   how the entire action chain can be audited.

This is **governed agency**, not merely model security.

## Why enterprises are struggling

The adoption/governance gap is already measurable.

Deloitte's 2026 State of AI in the Enterprise research found that only
**21% of surveyed organizations had a mature governance model for
agentic AI**. Yet **74% expected to be using AI agents at least
moderately by 2027**. [11]

KPMG reported in Q1 2025 that **82% of leaders expected risk management
to be the biggest challenge to their GenAI strategy**, while 73%
identified data privacy and security as an important decision factor
when selecting a model provider. [8]

By Q4 2025, KPMG reported that **80% of leaders considered cybersecurity
the greatest barrier to achieving AI strategy goals**, with data privacy
at 77% and data quality at 65%. [12]

By Q3 2026, banks were building explicit control layers around their agents.
The "AI harness layer" banking leaders describe most often includes **data
access controls (66%), security and identity controls (54%), and monitoring
of AI outputs (49%)**. Over the same quarter, the share of banking leaders
who do not let agents reach sensitive data without human oversight rose
from **51% to 75%**. [16]

![Banks' AI harness layer includes data access controls 66%, security and identity controls 54%, monitoring of AI outputs 49%, policy and guardrail enforcement 45%, model access management 44%.](../images/rationale-harness-layer.svg)

![Human oversight on sensitive data rose from 51% to 75%; data readiness as top challenge from 63% to 80%; confidence in governance capability from 59% to 77%.](../images/rationale-rising-expectations.svg)

Gartner's agentic-AI forecast explicitly identifies **inadequate risk
controls** as one of the reasons more than 40% of agentic projects are
expected to be canceled by the end of 2027. [5]

## Business consequence

Without governed agency:

-   agents may accumulate excessive authority;
-   delegated actions can lose the initiating user's identity and
    constraints;
-   tool authorization can become detached from business intent;
-   sensitive enterprise context can be sent to inappropriate models;
-   autonomous actions can exceed risk or budget limits;
-   accountability becomes difficult across agent-to-agent delegation;
-   governance is retrofitted after deployment rather than enforced at
    the interaction boundary.

## Enterprise requirement

> **Identity, authority, policy, risk, data controls, budget, and
> accountability must follow AI activity from context retrieval through
> delegated action and outcome.**

The relevant authorization question becomes contextual:

``` text
WHO
  + acting on behalf of WHOM
  + for WHAT INTENT
  + through WHICH AGENT
  + using WHICH MODEL / TOOL
  + against WHICH RESOURCE
  + using WHICH DATA
  + at WHAT RISK
  + under WHAT BUDGET
        ↓
     DECISION
```

Governance must be part of runtime execution, not merely a policy
document or pre-deployment review.

------------------------------------------------------------------------

# 6. Business Problem Five --- Intent to Verified Outcomes

## The problem

Enterprises ultimately do not need more AI activity.

They need business outcomes.

A successful model response, tool call, or agent run does not
necessarily mean the requested outcome occurred.

Enterprise work often spans:

``` text
Understand
    ↓
Contextualize
    ↓
Plan
    ↓
Authorize
    ↓
Execute
    ↓
Delegate
    ↓
Observe
    ↓
Recover / Adapt
    ↓
Verify
    ↓
OUTCOME
```

This may last seconds, hours, days, or longer. It may cross models,
tools, agents, enterprise systems, and human decision points.

Most AI systems are optimized around interactions. Enterprises need
infrastructure optimized around **outcomes**.

## Why enterprises are struggling

The market is moving toward agents precisely because enterprises want AI
to perform work rather than simply answer questions.

Microsoft's 2025 Work Trend Index found that **46% of leaders said their
organizations were already using agents to fully automate workstreams or
business processes**, while **82% expected to use digital labor to
expand workforce capacity within 12--18 months**. [13]

Yet agentic complexity creates a reliability gap. Gartner predicts that
more than 40% of agentic projects will be canceled by the end of 2027
because of cost, unclear business value, or inadequate controls. [5]

KPMG reported that the **complexity of agentic systems** was cited by
nearly two-thirds of leaders as the top barrier to implementing and
scaling agents for two consecutive quarters in 2025. [12]

Microsoft's 2026 Work Trend Index describes a similar organizational
gap: only **19% of surveyed AI users were in the "Frontier" category
where organizational capability and individual readiness were both
high**, while the majority occupied states where either individuals,
organizational systems, or both were not yet ready. [14]

The problem is therefore not simply agent execution.

It is reliable orchestration across organizational boundaries.

## Human judgment must scale differently

Human-in-the-loop remains essential, but requiring human approval for
every AI action does not scale.

The enterprise needs **decision classification**:

``` text
                       DECISION
                          │
                  classify consequence
                          │
             ┌────────────┼────────────┐
             ▼            ▼            ▼
          ROUTINE      UNCERTAIN     HIGH-RISK
             │            │            │
             ▼            ▼            ▼
          AUTONOMOUS    AUTOMATED      HUMAN
          EXECUTION     JUDGMENT       REVIEW
                           │
                           ▼
                    escalate if needed
```

Microsoft explicitly frames emerging organizations as human-agent
systems and argues that the appropriate human-agent ratio depends on the
task and consequence. [2]

PwC's 2026 guidance similarly argues that human oversight should
increase as agent autonomy and consequence increase, with agents
receiving verified identities, defined roles, task-specific permissions,
and auditable records. [15]

KPMG's Q3 2026 research found that **49% of surveyed organizations had
defined high-risk scenarios where autonomous AI decision-making was
prohibited**. [3]

This suggests an evolution from universal human approval toward
**risk-based human accountability**.

A future automated judgment/evaluation layer---such as Taffee's
emerging JEV concept---can potentially help classify decisions in near
real time, but that mechanism requires its own design and validation. It
should not be presented as a substitute for human accountability.

## Business consequence

Without outcome-oriented orchestration:

-   agents optimize individual steps instead of the business objective;
-   context is lost between stages;
-   retries can duplicate external effects;
-   human handoffs break workflow continuity;
-   failures leave partial work without clear recovery;
-   authorization may not survive delegation;
-   enterprises measure AI activity rather than business impact;
-   a technically successful workflow can still produce the wrong
    business result.

## Enterprise requirement

> **Enterprise AI must transform intent into governed, durable, and
> verifiably completed outcomes, with the appropriate combination of
> autonomous execution, automated judgment, and human decision-making.**

The unit of success should increasingly become:

> **verified outcome per unit of cost, risk, and human effort**

rather than model calls, tokens, agent runs, or tool executions.

------------------------------------------------------------------------

# 7. The Five Problems Reinforce One Another

These are not independent problems.

``` text
TRUSTED SHARED CONTEXT
          │
          ▼
OPTIMIZED TOKEN ECONOMICS
          │
          ▼
DEPENDABLE AI CAPABILITIES
          │
          ▼
GOVERNED AGENCY
          │
          ▼
INTENT → VERIFIED OUTCOME
```

In practice they operate as a system.

A dependable agent without trusted context can make the wrong decision.

Trusted context without efficient assembly becomes expensive to consume
repeatedly.

Reusable tools without qualification create operational risk.

Qualified capabilities without runtime governance can still be misused.

Governance without orchestration produces controls but not outcomes.

Orchestration without evidence cannot establish that the outcome was
correct.

The enterprise therefore needs these capabilities to converge into a
common operating foundation.

------------------------------------------------------------------------

# 8. What Enterprises Report, in One View

| Enterprise pressure | Evidence | Underlying problem |
| --- | --- | --- |
| AI spending is accelerating | $176.8B estimated enterprise spend on using AI as of September 2026, 5.4× year over year [19] | AI economics and operating discipline |
| Enterprise data is not AI-ready | 63% lack or are unsure about appropriate AI data-management practices [6] | Trusted Shared Context |
| Data blocks use cases | 55% avoided some GenAI use cases because of data issues [7] | Trusted Shared Context |
| AI cost is becoming governed | 74% require cost reviews; 43% enforce token or compute budgets [3] | Optimized Token Economics |
| AI estate is heterogeneous | 76% of enterprise AI solutions purchased rather than built [1] | Dependable AI Capabilities |
| Experiments struggle to scale | More than two-thirds expected 30% or fewer experiments to scale in the near term [10] | Capability and orchestration gap |
| Agents are arriving rapidly | 81% expected moderate or extensive agent integration within 12–18 months [2] | Governed Agency |
| Governance trails agents | Only 21% report mature agentic-AI governance [11] | Governed Agency |
| Risk remains a major barrier | 82% identified risk management as a major GenAI challenge [8] | Governed Agency |
| Enterprises want automated work | 46% reported agents automating workstreams or processes [13] | Intent to Verified Outcomes |
| Agent projects face cancellation | More than 40% forecast canceled by end of 2027 due to cost, unclear value, or inadequate controls [5] | All five problems converge |

------------------------------------------------------------------------

# 9. The Business Thesis

The enterprise AI market is entering a transition.

### Phase 1 --- Access to Intelligence

Organizations acquired copilots and model APIs.

### Phase 2 --- Enterprise Context

Models were connected to enterprise documents and data through RAG and
search.

### Phase 3 --- Agentic Execution

AI began calling tools, delegating work, and modifying enterprise
systems.

### Phase 4 --- Enterprise AI Operating Model

The emerging problem is no longer simply access to AI.

Organizations need a common foundation that can answer:

1.  **What do we know, and why should we trust it?**
2.  **How do we provide that knowledge efficiently to every AI
    consumer?**
3.  **Which models, tools, and agents can we depend on and reuse?**
4.  **Who is allowed to do what, under which constraints?**
5.  **Did the requested business outcome actually happen?**

These are the five foundational business problems behind Taffee.

## Product and adoption implication

The proposed open core should let a team run a useful connected workflow
with shared context, capability registration and evaluation, policy
integration, basic execution, and evidence through standard interfaces.
Opening contracts alone would leave the integration burden with each
adopter. The commercial thesis is to operate that same foundation
continuously across an enterprise: managed connectors and context,
distributed capability and runtime operations, governance
administration, durable evidence, AI economics, and reliability.

The first release is a narrower vertical slice: an Organizational
Context Engine that ingests code sources, preserves source evidence,
builds reusable context, and serves evidence-linked retrieval through
MCP/API. It should prove context quality and economics before claiming
that the full governed outcome loop is delivered. Later releases add
the other pillars without changing the underlying contracts.

The companion [industry observations](industry-observations.md) describe
the broad patterns across the industry, and the
[architecture principles](../architecture/principles.md) describe how Taffee
is designed to work with them. The separate
*Taffee: positioning* note states the product choice;
*Enterprise AI Operating Platform — Product Requirements and Open-Core
Definition* specifies the target architecture, boundary, and maturity
path. The market figures in this document motivate the opportunity;
they do not themselves establish product demand or measured savings for
Taffee.

------------------------------------------------------------------------

# 10. The Five Taffee Business Problems

## 1. Trusted Shared Context

> **Enterprises lack shared, evidence-backed organizational context that
> distinguishes facts, observations, claims, and inference while
> preserving provenance, freshness, and confidence.**

## 2. Optimized Token Economics

> **Context engineering and inference optimization are repeatedly solved
> by individual developers, teams, applications, and agents instead of
> once as shared enterprise infrastructure.**

## 3. Dependable AI Capabilities

> **Enterprises lack a consistent way to discover, evaluate, qualify,
> version, reuse, observe, and retire models, tools, and agents.**

## 4. Governed Agency

> **Enterprises lack a consistent way to preserve identity, delegated
> authority, policy, risk, cost controls, and accountability as AI
> systems access information and take actions.**

## 5. Intent to Verified Outcomes

> **Enterprises lack a dependable orchestration foundation that carries
> intent through context, planning, authorization, execution,
> delegation, human judgment, recovery, and verification to a measurable
> business outcome.**

------------------------------------------------------------------------

# 11. What Should Be Proven

These five problems provide the business hypothesis. Taffee should
be measured against them.

A useful platform should demonstrate that it can:

### Trusted Context

-   increase evidence-backed answer accuracy;
-   expose conflicting or stale evidence;
-   reduce unsupported claims;
-   preserve source/version provenance.

### Token Economics

-   reduce repeated context discovery;
-   reduce context tokens per successful task;
-   reuse embeddings, retrieval results, and stable context;
-   reduce total inference cost per verified outcome.

### Dependable Capabilities

-   increase reuse of existing tools and agents;
-   increase reuse of qualified existing models;
-   reduce duplicate capability creation;
-   identify regressions before production use;
-   make qualification and ownership visible;
-   reproduce prepared data and evaluation inputs for a model release;
-   shorten time from model candidate to approved deployment while
    preserving test, approval, and compliance evidence.

### Governed Agency

-   preserve actor and delegated identity;
-   correctly block unauthorized actions;
-   enforce data-egress, risk, and budget constraints;
-   reconstruct the full decision and action chain.

### Verified Outcomes

-   increase complete-task success;
-   recover from interruption without losing workflow state;
-   preserve context across agent and human handoffs;
-   verify target state rather than assuming execution success;
-   reduce human review while preserving human accountability for
    consequential decisions.

These measurements move the discussion from architecture to business
value.

------------------------------------------------------------------------

# 12. Conclusion

Enterprise AI does not primarily suffer from a shortage of models.

It suffers from a shortage of **shared enterprise infrastructure around
those models**.

Organizations are moving from copilots to agents, from answers to
actions, and from experiments to operational systems. As that transition
occurs, five problems become increasingly important:

**Trusted Shared Context.**\
**Optimized Token Economics.**\
**Dependable AI Capabilities.**\
**Governed Agency.**\
**Intent to Verified Outcomes.**

The opportunity is to solve these once at the enterprise level rather
than repeatedly inside every AI application.

That is the business foundation for Taffee's proposed open core: a usable,
inspectable starting point that teams can operate and extend, with shared
context as its first public proof. The opportunity is credible only if the
product reduces repeated engineering work while preserving evidence,
authorization, and quality across use cases.

------------------------------------------------------------------------

# Sources

1.  Menlo Ventures, **"2025: The State of Generative AI in the
    Enterprise."**\
    https://menlovc.com/perspective/2025-the-state-of-generative-ai-in-the-enterprise/

2.  Microsoft, **"2025 Work Trend Index: The Year the Frontier Firm Is
    Born."** April 23, 2025.\
    https://www.microsoft.com/en-us/worklab/work-trend-index/2025-the-year-the-frontier-firm-is-born

3.  KPMG, **"AI Quarterly Pulse Survey --- Q3 2026."** September 2026.\
    https://kpmg.com/us/en/articles/2025/ai-quarterly-pulse-survey.html

4.  Gartner, **"Why 50% of GenAI Projects Fail --- And How to Beat the
    Odds."** January 26, 2026.\
    https://www.gartner.com/en/articles/genai-project-failure

5.  Gartner, **"Gartner Predicts Over 40% of Agentic AI Projects Will Be
    Canceled by End of 2027."** June 25, 2025.\
    https://www.gartner.com/en/newsroom/press-releases/2025-06-25-gartner-predicts-over-40-percent-of-agentic-ai-projects-will-be-canceled-by-end-of-2027

6.  Gartner, **"Lack of AI-Ready Data Puts AI Projects at Risk."**
    February 26, 2025.\
    https://www.gartner.com/en/newsroom/press-releases/2025-02-26-lack-of-ai-ready-data-puts-ai-projects-at-risk

7.  Deloitte, **"Data and Risk Remain Key Challenges to Scaling
    Generative AI."** State of Generative AI in the Enterprise.\
    https://www2.deloitte.com/us/en/pages/about-deloitte/articles/press-releases/state-of-generative-ai-Q3.html

8.  KPMG, **"AI Quarterly Pulse Survey."** April 16, 2025.\
    https://kpmg.com/us/en/media/news/q1-ai-pulse-2025.html

9.  IBM Institute for Business Value, **2025 CEO Study.** May 6, 2025.\
    https://newsroom.ibm.com/2025-05-06-ibm-study-ceos-double-down-on-ai-while-navigating-enterprise-hurdles

10. Deloitte, **"The Path to Sustainable Generative AI Value Balances
    Passion, Pragmatism and Patience."** January 21, 2025.\
    https://www.deloitte.com/us/en/about/press-room/state-of-generative-ai.html

11. Deloitte, **"AI Agents Are Scaling Faster Than Their Guardrails."**
    April 24, 2026.\
    https://www.deloitte.com/us/en/insights/topics/emerging-technologies/ai-agents-scaling-faster.html

12. KPMG, **"AI at Scale: How 2025 Set the Stage for Agent-Driven
    Enterprise Reinvention in 2026."**\
    https://kpmg.com/us/en/media/news/q4-ai-pulse.html

13. Microsoft, **2025 Annual Work Trend Index --- Frontier Firm
    findings.**\
    https://blogs.microsoft.com/blog/2025/04/23/the-2025-annual-work-trend-index-the-frontier-firm-is-born/

14. Microsoft, **"2026 Work Trend Index: Agents, Human Agency, and the
    Opportunity for Every Organization."** May 5, 2026.\
    https://www.microsoft.com/en-us/worklab/work-trend-index/agents-human-agency-and-the-opportunity-for-every-organization

15. PwC, **"AI Agents as Workforce Counterparts --- What Governance
    Should Look Like."** July 17, 2026.\
    https://www.pwc.com/us/en/industries/tmt/library/trust-and-safety-outlook/ai-agents-workforce-governance.html

16. KPMG, **"AI Quarterly Pulse Survey --- Banking, Q3 2026."** October
    2026. 100 U.S. banking leaders at organizations with $1 billion or more
    in revenue; fielded August 10 to September 14, 2026.\
    https://kpmg.com/kpmg-us/content/dam/kpmg/pdf/2026/banking-aipulsesurvey-q3.pdf

17. Mavvrik and Benchmarkit, **"2026 State of AI Cost Governance."** July
    2026. 396 enterprise organizations; fielded April to May 2026.
    Sponsored by an AI cost-management vendor.\
    https://www.mavvrik.ai/state-of-ai-cost-governance-report/

18. OutSystems, **"The State of AI Development 2026: Navigating the Shift
    to Agentic AI."** Global survey of 1,900 IT leaders.\
    https://www.outsystems.com/1/state-ai-development/

19. Menlo Ventures, **"2026: The State of Enterprise AI."** November 3,
    2026. Survey of nearly 400 U.S. enterprise decision-makers, fielded
    September 8 to 26, 2026; spending estimated by Menlo from survey
    responses, public filings and third-party reports.\
    https://menlovc.com/perspective/2026-the-state-of-enterprise-ai/

[1]: https://menlovc.com/perspective/2025-the-state-of-generative-ai-in-the-enterprise/
[2]: https://www.microsoft.com/en-us/worklab/work-trend-index/2025-the-year-the-frontier-firm-is-born
[3]: https://kpmg.com/us/en/articles/2025/ai-quarterly-pulse-survey.html
[4]: https://www.gartner.com/en/articles/genai-project-failure
[5]: https://www.gartner.com/en/newsroom/press-releases/2025-06-25-gartner-predicts-over-40-percent-of-agentic-ai-projects-will-be-canceled-by-end-of-2027
[6]: https://www.gartner.com/en/newsroom/press-releases/2025-02-26-lack-of-ai-ready-data-puts-ai-projects-at-risk
[7]: https://www2.deloitte.com/us/en/pages/about-deloitte/articles/press-releases/state-of-generative-ai-Q3.html
[8]: https://kpmg.com/us/en/media/news/q1-ai-pulse-2025.html
[9]: https://newsroom.ibm.com/2025-05-06-ibm-study-ceos-double-down-on-ai-while-navigating-enterprise-hurdles
[10]: https://www.deloitte.com/us/en/about/press-room/state-of-generative-ai.html
[11]: https://www.deloitte.com/us/en/insights/topics/emerging-technologies/ai-agents-scaling-faster.html
[12]: https://kpmg.com/us/en/media/news/q4-ai-pulse.html
[13]: https://blogs.microsoft.com/blog/2025/04/23/the-2025-annual-work-trend-index-the-frontier-firm-is-born/
[14]: https://www.microsoft.com/en-us/worklab/work-trend-index/agents-human-agency-and-the-opportunity-for-every-organization
[15]: https://www.pwc.com/us/en/industries/tmt/library/trust-and-safety-outlook/ai-agents-workforce-governance.html
[16]: https://kpmg.com/kpmg-us/content/dam/kpmg/pdf/2026/banking-aipulsesurvey-q3.pdf
[17]: https://www.mavvrik.ai/state-of-ai-cost-governance-report/
[18]: https://www.outsystems.com/1/state-ai-development/
[19]: https://menlovc.com/perspective/2026-the-state-of-enterprise-ai/
