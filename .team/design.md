# Design: EA overall information model, target vision
Run: 2026-12-09-vision · Status: approved · Approved by: Georg, 2026-12-09
· Delta 1 (design answer to the modeler, 2026-12-09): approved (1b, 1c) · Approved by: Georg, 2026-12-10, see below
· Delta 2 (design answer to the modeler, 2026-12-10): representation only, no approval needed, see below

### Changes after approval

| Delta | Sections | Change | Needs approval |
|---|---|---|---|
| 1a | D3, 4.1, A18 | LeanIX consumer copy of application service = Application subtype *Deployment*, read-only, fed from ServiceNow. Alternative (b) in D3 now rejects only Deployment as a **master**. No change to mastership, object types or flows. | no (clarification of the native representation) |
| 1b | D12 (new), D8, 4.1, A19 | LeanIX holds risk, finding and third-party-engagement references as read-only fields on the affected fact sheets, not as fact sheets. The links `risk-affects-object`, `finding-raised-on-object` and `engagement-covers-vendor-service` get LeanIX as consumer and travel in `archer-to-leanix-criticality`. | **yes** (adds relationship consumers) |
| 1c | D12, D8 | `control-mitigates-risk` gets Adonis as consumer and travels in `archer-to-adonis-grc`. | **yes** (adds a relationship consumer) |
| 2a | D12, A19, 4.1 | LeanIX GRC references (answer to modeler, review-1 F1, 2026-12-10): per affected fact sheet and per GRC object type, one read-only String field with the Archer ids (as Markdown links to Archer) plus a few read-only aggregate fields (Single Select / Integer). Per-record details stay in Archer. Same pattern for risk, finding and third-party engagement. | no (native representation only) |
| 2b | 4.5, D12, A20, Q14 | Adonis capability concept (answer to modeler, review-1 F2, 2026-12-10): ADONIS has no standard capability model type. The consumer copy of business-capability is a configured object class in a consumer pool (A20, unverified). Fallback without library change: a reference attribute on the process holding LeanIX capability ids. Mastership of `process-realizes-capability` stays in Adonis in both cases. New open question Q14. | no (native representation, new assumption and open question) |

Mastership, the object and relationship types, the flow ids and the wave plan do not change.
Flows stay in the same waves (W3); only their lists of carried relationships get longer.

Input: Georg's partial draft v0.1 (core proposal, assumptions A1-A8, design principles
1-8), passed in by the Lead. `context/` is empty, so every fact about how a tool is
configured here is an assumption marked **unverified** (section 3) and has an open
question (section 8). None of them blocks this vision. They block the detailed design
of the wave they belong to.

## 1. Vision and scope

**Goal.** One information model across the six EA-relevant tools. Every object type
has exactly one master tool. Other tools hold read-only references, keyed by a global
id that the master issues. Integrations carry objects from their master to the tools
that consume them. We get to this target in waves. Each wave changes only a few
integrations and never leaves a consumer without a source.

**Target picture in one sentence per tool.**

| Tool (id) | Role in the target | Masters (summary) |
|---|---|---|
| SAP LeanIX (`leanix`) | Logical and target architecture | Business capability, application, interface, data object, technology category; technology standard status |
| ServiceNow ITSM/SPM (`servicenow`) | Service portfolio and operations; in-model hub for people and organisation data | Business service, technology service, organisational unit, person, support group, vendor, location, incident |
| ServiceNow CMDB (`servicenow-cmdb`) | What actually runs (CSDM) | Application service (service instance), infrastructure CI, technology product (product model), operational dependencies |
| RSA Archer (`archer`) | Governance, risk, compliance, resilience | Risk, control, policy, finding, third-party engagement, business impact assessment; criticality attributes |
| BOC Adonis (`adonis`) | How the business works | Business process, process role, process-to-application and process-to-control placement |
| Clarity PPM (`clarity`) | Change and money | Strategic objective, portfolio, demand, initiative (program/project), investment financials |

**In scope.** Object types that are used by more than one of the six tools, their
cross-tool relationships, mastership (object level plus a few attribute exceptions),
the target integration flows, and the wave plan.

**Non-goals.**
- Objects that live in only one tool and are not used anywhere else (e.g. LeanIX Platform,
  Clarity timesheets, Adonis BPMN gateways). Tools keep them; the model ignores them.
- HR, IAM, ERP/procurement, data catalog and security tooling (vulnerability scanners,
  SIEM). They are treated as **external origins** at the boundary (A7). See Q1.
- Tool configuration work, licence decisions, and implementation of integrations.
  The model says *what* flows and *who wins*, not how a connector is configured.
- CSDM 5 digital product and value stream modeling. Deferred to wave 5 (Q7).

## 2. Requirements

Each requirement can be checked by the Reviewer against `model/**`.

- **R1** Every object type in D4 has a file `model/objects/<id>.md` whose `master`
  equals the master in D4 and whose `consumers` equals the consumers in D4.
- **R2** Every relationship type in D5 has a file `model/relationships/<id>.md` with
  the `from`, `to`, `cardinality` and `master` given in D5.
- **R3** `model/mastership/matrix.md` lists every object type from D4 and every
  attribute exception from D6 as rows and the six tool ids as columns. Each cell is one
  of `M` (master), `C` (consumer), `-` (not used). Each row has exactly one `M`.
- **R4** Every `C` in the matrix is fed by an integration flow from D8, or the cell
  carries a note `external: <origin>` or `manual: <reason>`.
- **R5** Every object file names its global key (`identifier`) and states that the master
  issues it (D3). Consumers store it in a named field (the field name may be "to be
  confirmed, Qn").
- **R6** Every object and relationship file has a "Native representation" section with
  the native concept per tool that uses it (LeanIX fact sheet type/subtype, CSDM class
  and table, Archer application, Adonis model type/object class, Clarity object).
  Where the native concept depends on local configuration, the text says
  "unverified, see A<n>" instead of stating it as fact.
- **R7** Every integration file in D8 has front matter per conventions, a field mapping
  at the level of objects and key attributes, the conflict rule "master wins, consumer
  fields are read-only" (D2) and a "what breaks if it stops" paragraph. Because current
  integrations are unknown, `status` is `new` unless context says otherwise, and the body
  says "replaces current feeds, if any (Q3)".
- **R8** One wave file per wave in section 6 (`wave-0` to `wave-5`), listing the
  integrations it introduces, changes or retires by id, cut-over, fallback and
  disruption assessment. No wave retires a flow before its replacement is live
  (same wave or earlier).
- **R9** Every file has a `design_ref` pointing to an existing heading in this document
  (e.g. `design.md#d4-object-types-and-mastership`).
- **R10** No file states a tool-configuration fact that is not in `context/` or in
  section 3 of this design.
- **R11** `name` is neutral (tool-independent); tool vocabulary appears only in the
  native representation section.

## 3. Assumptions

A1-A8 come from Georg's v0.1. A9-A17 are added from research. All are **unverified**
because `context/` is empty. "Load-bearing for" names the wave whose detailed design
depends on it.

| # | Assumption | Verified? | Load-bearing for |
|---|---|---|---|
| A1 | LeanIX is SAP LeanIX EAM and already holds the application portfolio and a capability map. | unverified (Q3) | W1 |
| A2 | ServiceNow runs ITSM and a CMDB that follows or is moving to CSDM; Discovery feeds infrastructure CIs. | unverified (Q3, Q9) | W1 |
| A3 | ServiceNow APM (now "Enterprise Architecture") and SPM are not in use. | unverified (Q2) | W1, W4 |
| A4 | Archer is used for operational risk, controls, policies, findings, third-party risk and BIA. | unverified (Q3) | W3 |
| A5 | Adonis holds the process landscape and process models, including roles and the IT systems used in process steps. | unverified (Q3) | W2 |
| A6 | Clarity is Broadcom Clarity PPM and holds investments, budgets, resources and project status. | unverified (Q3) | W4 |
| A7 | HR, IAM and ERP/procurement sit outside the six tools and are the true origin of organisational units, people and vendors. | unverified (Q1) | W0 |
| A8 | Today's integrations are mostly point-to-point, partly vendor connectors; applications are maintained in more than one tool. | unverified (Q3) | all |
| A9 | The SAP LeanIX ServiceNow integration is licensed or can be licensed. The vendor docs say it is only available with the LeanIX *Technology Risk and Compliance* product. | unverified (Q10) | W1 |
| A10 | ServiceNow holds product models (software and hardware) for the technology in use, through Discovery and/or SAM/HAM. | unverified (Q9) | W1 |
| A11 | There is no central integration platform or MDM hub that all six tools already use. | unverified (Q11) | D7 |
| A12 | LeanIX uses meta model v4 (Business Context with a Process subtype, Application subtypes optional). | unverified (Q3) | W1, W2 |
| A13 | Adonis is a recent release with a REST API. There is no BOC connector for LeanIX (the BOC connector is released for ADOIT only), so Adonis-LeanIX is a custom integration. | partly verified (vendor docs); local release unverified | W2 |
| A14 | Archer has the core records an integration needs (applications, business processes, business units, third-party profiles) in a business hierarchy. Which ones are licensed is unknown. | unverified (Q3) | W3 |
| A15 | Clarity's investment types *Application* and *Service* are not used to keep a second application or service inventory. | unverified (Q8) | W4 |
| A16 | The organisation is subject to at least one regulation that requires an ICT asset/third-party register and criticality classification (DORA, NIS2, BAIT/ISO 27001 are candidates). | unverified (Q4) | W3 |
| A17 | Clarity resources (people) are fed from HR/IAM today, not from ServiceNow. | unverified (Q3) | W4 |
| A18 | The LeanIX Application subtype *Deployment* is enabled or can be enabled, and the LeanIX ServiceNow integration can map service instances to it (vendor docs say it maps "Application Services"). Delta 1a. | partly verified (vendor docs); local configuration unverified (Q3, Q10) | W1 |
| A19 | LeanIX fact sheets Application, Business Context, Provider and Deployment can take read-only custom fields for external GRC references: per GRC object type one String field with the Archer ids and a few Single Select / Integer aggregate fields (D12). Custom fields are scalar or select only; there is no repeating field type, and External Id is not available for custom fields. Adonis can relate a control to a risk between its Control Pool and Risk Pool. Delta 1b, 1c, 2a. | field types and read-only option verified (vendor docs, 4.1); local configuration unverified (Q3) | W3 |
| A20 | The Adonis library can be configured with an object class for business capabilities (consumer copy, e.g. in a dedicated capability pool) that a process can be related to. ADONIS has no standard capability model type (4.5). If the library cannot be changed, the fallback is a reference attribute on the process that holds LeanIX capability ids (D12). Delta 2b. | standard library verified (vendor docs, 4.5); local configurability unverified (Q14) | W2 |

## 4. Research

What each tool natively supports, with what this design takes from it.

### 4.1 SAP LeanIX (EAM)

- Meta model v4 has 12 fact sheet types in four layers: Strategy and Transformation
  (Objective, Platform, Initiative), Business Architecture (Organization, Business
  Capability, Business Context), Application and Data (Application, Interface,
  Data Object), Technical Architecture (IT Component, Tech Category, Provider).
  Application is "the central entity linking business and IT". Business Context covers
  processes, value streams and business products. Application subtypes *Deployment* and
  *Microservice* are optional. [LeanIX meta model](https://docs-eam.leanix.net/docs/meta-model),
  [Delta to v3](https://docs-eam.leanix.net/docs/delta-to-meta-model-v3)
- Initiatives: LeanIX "is not a project management tool". Keep Initiatives aggregated
  (two to three levels: Program, Project, Epic, Idea) and synchronized with the PPM tool,
  which holds the detail. [Initiative modeling guidelines](https://docs-eam.leanix.net/docs/initiative-modeling-guidelines)
- Deployments (Delta 1a): LeanIX describes them as "technical instances of an application
  in different environments", linked to their parent business application (they do not
  exist on their own and have no direct relation to capabilities or business contexts).
  LeanIX "strongly recommend[s] automating the creation and management of deployment fact
  sheets" from a CMDB and names the ServiceNow integration, which maps "Application
  Services". [Deployment and Microservice Modeling Guidelines](https://docs-eam.leanix.net/docs/deployment-and-microservice-modeling-guidelines)
- Risk (Delta 1b): SAP LeanIX Technology Risk and Compliance adds no risk or compliance
  fact sheet type. Risk is assessed through IT Component attributes, relations and reports.
  [Technology Risk and Compliance](https://docs-eam.leanix.net/docs/deep-dive-technology-risk-management)
- Custom fields (Delta 2a): field types are String (Markdown links allowed), Integer, Double,
  Single Select and Multiple Select. Base Field and External Id are built-in only, not
  available for custom fields. There is no repeating or table field type. Fields can be
  set to "Is read-only". [Fact Sheet Fields](https://docs-eam.leanix.net/docs/fact-sheet-fields)
- Taken: LeanIX is master for logical architecture objects; Initiative in LeanIX is a
  consumer copy of Clarity's investments (D4). Deployment is the read-only consumer copy of
  the application service (D3). GRC objects appear in LeanIX as reference fields, not
  fact sheets (D12).

### 4.2 LeanIX and ServiceNow integration

- Scope: Applications, Business Capabilities and IT Components (hardware and software)
  plus their relations. Each table mapping has its own direction and source of truth.
  Default configuration is compatible with CSDM 4.0. Sync modes *Additive*,
  *Conservative* and *Overwrite* control deletes on the target. Available only with the
  SAP LeanIX Technology Risk and Compliance product.
  [LeanIX ServiceNow integration](https://docs-eam.leanix.net/docs/servicenow)
- Vendor guidance: "applications and business capabilities should be mastered in SAP
  LeanIX". IT components (infrastructure) are mastered in ServiceNow. Vendor lifecycle
  data comes from the LeanIX reference catalog. Application-to-IT-component links come
  from `cmdb_rel_ci` through a graph rule constraint, because under CSDM the business
  application reaches infrastructure only through the application service.
  [FAQ ServiceNow integration](https://docs-eam.leanix.net/docs/faqs-servicenow-integration)
- Mapping examples: Business Application ↔ `cmdb_ci_business_app`; IT Component Software ↔
  `cmdb_software_product_model`; IT Component Hardware ↔ `cmdb_hardware_product_model`;
  Tech Category ↔ `cmdb_model_category`. Subscriptions map to ServiceNow user and group
  references. [Fact sheet mapping](https://docs-eam.leanix.net/docs/servicenow-fact-sheet-mapping)
- Taken: the application hinge (D3, D4), technology product mastered in ServiceNow
  (changes v0.1, see D9), and the Additive sync mode as the containment tool in wave 1.

### 4.3 ServiceNow CSDM and ITSM/SPM

- CSDM 5 has five lifecycle domains, Ideation and Strategy (new), Design and Planning,
  Build and Integration, Service Delivery and Service Consumption, plus Foundation and
  Manage Portfolio. It is additive and backward-compatible with CSDM 4. "Application
  service" is now *service instance* (`cmdb_ci_service_auto`), "technical service" is
  now *technology management service* (`cmdb_ci_service_technical`). Business service
  is `cmdb_ci_service_business`.
  [CSDM 4 vs 5](https://www.servicenow.com/community/cmdb-articles/csdm-4-0-vs-csdm-5-0/ta-p/3400542),
  [CSDM conceptual model](https://www.servicenow.com/docs/r/servicenow-platform/common-service-data-model-csdm/csdm-conceptual-model.html)
- Design and Planning tables: Business Capability (`cmdb_ci_business_capability`, up to
  six levels), Business Application (`cmdb_ci_business_app`), Information Object
  (`cmdb_ci_information_object`). Relations: capability *Provides* business application;
  business application *Uses* information object; business application *Consumes*
  application service. [Design and Planning domain](https://www.servicenow.com/docs/bundle/zurich-servicenow-platform/page/product/csdm-implementation/concept/design-domain.html)
- ServiceNow Enterprise Architecture (formerly APM) works on exactly these tables. If it
  were used alongside LeanIX, both would compete for application and capability
  mastership. [EA and CSDM tables](https://www.servicenow.com/docs/r/yokohama/application-portfolio-management/enterprise-architecture/apm-use-case.html)
- Taken: CSDM tables are the native ServiceNow representation; ServiceNow holds the
  Design-domain records as **consumer copies** from LeanIX (D3); ServiceNow EA/APM is
  not used as a master (D10).

### 4.4 RSA Archer

- IT Risk Management has a risk register and an IT control repository and catalogs
  organisational hierarchies and IT assets. [Archer IT Risk Management](https://community.archerirm.com/hc/en-us/articles/52147406401683-Archer-IT-Risk-Management)
- Business Impact Analysis covers products and services, business processes and their
  supporting infrastructure, with dependency mapping. [Archer BIA](https://community.archerirm.com/hc/en-us/articles/52147299828499-Archer-Business-Impact-Analysis)
- Third Party Engagement and Issues Management are separate use cases.
  [Third Party Engagement](https://community.archerirm.com/hc/en-us/articles/52147432352659-Archer-Third-Party-Engagement),
  [Issues Management](https://community.archerirm.com/hc/en-us/articles/52147446192019-Archer-Issues-Management)
- Archer's ServiceNow integration (Archer Exchange) brings incidents, findings and
  devices from ServiceNow into Archer. Data can also go back to ServiceNow if the JSON
  mappings are changed. [Archer ServiceNow integration](https://community.archerirm.com/hc/en-us/articles/52147531080467-Introducing-the-ServiceNow-Integration-with-Archer-Seamless-Data-Synchronization-for-Enhanced-Risk-Management)
- Taken: Archer masters GRC objects and is the source of criticality; it consumes the
  asset inventory (applications, processes, vendors, services), not masters it (D4, D6).

### 4.5 BOC Adonis

- Model types: Process Landscape, Business Process Diagram, Working Environment Model
  (organisation), IT System Model, Document Model, Data Model, Risk Pool, Control Pool,
  Control Objective Pool, Product Model. [Adonis model types](https://docs.boc-group.com/adonis/en/docs/user_manual/mty-000000/)
- ADONIS Connect for Enterprise Architecture synchronises processes and IT assets with
  an EA repository. Each asset has a designated primary source with editing rights.
  It is released for ADOIT only; other EA tools need an open REST API.
  [ADONIS Connect for EA](https://knowledge.boc-group.com/en/module/adonis-connect-for-enterprise-architecture/)
- Capabilities (Delta 2b): the standard ADONIS BPMS application library has no capability
  model type or class. The Product Model holds products and their components; the
  Cross-Domain Model is a free-form model over existing object types and adds no new class.
  [Adonis model types](https://docs.boc-group.com/adonis/en/docs/user_manual/mty-000000/).
  Capability maps are an ADOIT concept in BOC's portfolio.
  [ADOIT capability based planning](https://docs.boc-group.com/adoit/en/solution-guides/capability-based-planning/)
- Taken: Adonis is master for processes and process roles. Its IT System Model and
  Risk/Control Pools become consumer pools fed from LeanIX and Archer (D4). The BOC
  pattern of one primary source per asset with editing rights only there matches D2.
  Business capabilities need a configured class (A20) or the attribute fallback (D12).

### 4.6 Clarity PPM

- Investment types: Project, Program (treated as a project), Application, Asset, Product,
  Idea, Service, Other Work, plus custom investments that can join hierarchies.
  [Clarity investment types](https://ftpdocs.broadcom.com/cadocs/0/CA%20Clarity%20PPM%2013%200%2000-ENU/Bookshelf_Files/HTML/portmgt/1669555.html),
  [Custom investment in a hierarchy](https://knowledge.broadcom.com/external/article/237656/adding-a-custom-investment-to-a-hierarch.html)
- Clarity has no vendor connector to LeanIX that we could find. Third-party iPaaS
  connectors exist (e.g. Workato). [Workato Clarity connector](https://docs.workato.com/en/connectors/clarity.html)
- Taken: Clarity masters investments and their financials. The *Application* and
  *Service* investment types overlap with LeanIX and ServiceNow. If they are used, they
  become references keyed by the LeanIX or ServiceNow id (D10, A15).

### 4.7 Regulatory drivers (context for criticality)

- The DORA register of information needs ICT third-party providers, contractual
  arrangements and the functions they support, with a defined data model.
  [EBA data model for DORA RoI](https://www.eba.europa.eu/sites/default/files/2024-11/0f0f79a0-6f9d-413f-b6f3-917371e404ba/Data%20Model%20for%20DORA%20RoI.pdf)
- Taken: if DORA applies (A16, Q4), the vendor, third-party engagement, business service
  and application chain must be joinable by key across ServiceNow, Archer and LeanIX.
  This is why W0 (keys) comes before W3 (risk).

## 5. Design decisions

### D1 Mastership principles (from v0.1, kept)

1. One master per object type; all others hold read-only references.
2. Mastership follows the accountable role: the tool where the accountable person works
   and where the lifecycle is decided.
3. Attribute-level exceptions are explicit and few (D6). There are three.
4. Logical vs physical split: LeanIX holds the logical and target state, ServiceNow
   holds what runs. The business application is the hinge object (D3).
5. One global key per object, issued by its master.
6. Replicate by reference, not by copy: consumers store the key plus the few attributes
   they need for their own processes, all read-only.
7. Follow standards: CSDM for ServiceNow, LeanIX meta model v4, ArchiMate vocabulary for
   neutral names.
8. Additive change first: expand, migrate, contract.

Added by this design:

9. **Relationship mastership is separate from object mastership.** The master of a
   relationship is the tool where the person accountable for *the link* works. It can
   differ from the masters of both ends (e.g. process-uses-application is in Adonis).
10. **External origins stay at the boundary.** For people, organisational units and vendors,
    the in-model master is the tool that receives them from the external origin and is the
    distribution point for the six tools (ServiceNow). The model records the origin in the
    object file. It does not model HR/IAM/ERP integrations (Q1).

### D2 Conflict rule

Master wins. In a consumer tool, fields fed by an integration are read-only. A consumer
may add its own attributes (e.g. ServiceNow support group on a business application)
only if they are not in the master's attribute list. Creation in a consumer is not
allowed: a missing object is requested from the master. Alternative considered:
last-writer-wins bidirectional sync. Rejected because it hides accountability and
creates loops.

### D3 The hinge: application

- *Application* (ArchiMate application component, LeanIX Application, CSDM business
  application) is mastered in LeanIX. LeanIX issues the global application id.
- ServiceNow `cmdb_ci_business_app` records are consumer copies created by the LeanIX
  connector (direction LeanIX → ServiceNow). ITSM keeps using them as today. The global
  id is stored on the record, and the ServiceNow `sys_id` goes back to LeanIX as an
  external id so the two can be matched.
- Everything below the application (application service, CIs, technology products) is
  mastered in ServiceNow CMDB. The link "application consumes application service" is
  mastered in ServiceNow (D5), because the service owner creates the service instance.
- Alternatives considered: (a) ServiceNow masters business applications and LeanIX
  imports them. Rejected: it goes against vendor guidance (4.2), and the application
  lifecycle (plan, phase-in, retire) starts before anything exists in the CMDB.
  (b) Make LeanIX Deployments the **master** of application services (architects create
  them in LeanIX). Rejected: it would create a second master for service instances.
- **LeanIX consumer copy of the application service (Delta 1a, clarification).** In LeanIX
  the application service is an Application fact sheet of subtype *Deployment*, created and
  updated only by `servicenow-cmdb-to-leanix-technology`, read-only in LeanIX, global id
  (ServiceNow sys_id) as external id. `application-consumes-application-service` is the
  Deployment's parent relation to its business Application (consumer copy). This is the
  vendor-recommended pattern (4.1). Per LeanIX guidance, IT components may be linked to the
  Deployment. The consumer copy of `application-uses-technology-product` may therefore sit on
  the Deployment and roll up to the Application; the integration file decides (run 2).
  If the Deployment subtype cannot be enabled (A18), the fallback is a read-only multi-value
  field on the Application with the service instance ids. That changes only the native
  representation, not the model.

### D4 Object types and mastership

M = master, C = consumer. Id = file name in `model/objects/`. "Key" is the global
identifier issued by the master.

| Id | Neutral name | Master | Consumers | Key | Rationale |
|---|---|---|---|---|---|
| `strategic-objective` | Strategic objective | clarity | leanix | Clarity objective id | Strategy and portfolio office sets objectives and measures investments against them in Clarity. LeanIX Objective is a consumer for architecture alignment. |
| `portfolio` | Portfolio | clarity | leanix | Clarity portfolio id | Portfolio managers work in Clarity. |
| `demand` | Demand (idea) | clarity | leanix | Clarity idea id | Investment demand is triaged in Clarity (A3: SPM demand not used). |
| `initiative` | Initiative (program, project) | clarity | leanix, archer | Clarity investment id | Lifecycle, budget and status live in Clarity. LeanIX keeps two to three aggregated levels (4.1). Archer uses it for project risk scope. |
| `business-capability` | Business capability | leanix | servicenow-cmdb, adonis, clarity, archer | LeanIX fact sheet id | EA owns the capability map. |
| `business-process` | Business process | adonis | leanix, archer, servicenow-cmdb | Adonis object id | Process owners model in Adonis (A5). |
| `process-role` | Process role | adonis | archer | Adonis object id | Defined by process owners; Archer uses it for segregation-of-duties controls. |
| `organizational-unit` | Organisational unit | servicenow | leanix, adonis, archer, clarity | ServiceNow sys_id (origin: HR, A7) | ServiceNow is the in-model distribution point (D1.10). |
| `person` | Person | servicenow | leanix, archer, clarity, adonis | ServiceNow user id (origin: IAM/HR) | As above. Clarity resource references the person key (A17). |
| `support-group` | Support group | servicenow | leanix | ServiceNow group sys_id | Operational assignment is managed in ITSM. |
| `vendor` | Vendor (legal entity) | servicenow | leanix, archer, clarity | ServiceNow company sys_id (origin: ERP, A7) | Company record is the shared reference for contracts, models and incidents. |
| `location` | Location | servicenow | archer, leanix | ServiceNow location sys_id | Used by CMDB, BIA and resilience. |
| `application` | Application | leanix | servicenow-cmdb, adonis, archer, clarity | LeanIX fact sheet id | D3. |
| `interface` | Interface (data flow) | leanix | archer | LeanIX fact sheet id | Architects document integrations; Archer uses them to scope data-transfer risks. |
| `data-object` | Data object | leanix | servicenow-cmdb, archer, adonis | LeanIX fact sheet id | EA and data owners define logical data. Classification is an exception (E1). |
| `technology-category` | Technology category | leanix | servicenow-cmdb | LeanIX fact sheet id | The technology standards taxonomy is governed by EA. |
| `technology-product` | Technology product (software/hardware model) | servicenow-cmdb | leanix, archer | ServiceNow product model sys_id | Discovered and licensed in ServiceNow; vendor guidance (4.2). Standard status is an exception (E3). |
| `application-service` | Application service (service instance) | servicenow-cmdb | leanix, archer | ServiceNow CI sys_id | Service owners create it; it carries operational dependencies. |
| `infrastructure-ci` | Infrastructure CI | servicenow-cmdb | archer | ServiceNow CI sys_id | Discovery (A2). Archer gets them only for BIA dependency and device findings. |
| `business-service` | Business service (incl. offerings) | servicenow | leanix, archer | ServiceNow sys_id | Service portfolio is managed in ServiceNow. |
| `technology-service` | Technology management service | servicenow | archer | ServiceNow sys_id | As above. |
| `incident` | Incident | servicenow | archer | ServiceNow incident number | Operations; Archer uses major incidents for loss events and regulatory reporting. |
| `risk` | Risk | archer | adonis, leanix | Archer record id | Risk owners work in Archer (A4). |
| `control` | Control | archer | adonis | Archer record id | Control owners and testing live in Archer. Adonis Control Pool becomes a consumer pool. |
| `policy` | Policy (incl. authoritative source) | archer | adonis | Archer record id | Compliance function. |
| `finding` | Finding (issue) | archer | leanix, servicenow | Archer record id | Issues Management. ServiceNow consumes for remediation tracking in wave 5. |
| `third-party-engagement` | Third-party engagement (incl. contract metadata) | archer | leanix, servicenow | Archer record id | Third-party risk owner; holds the DORA-relevant contractual arrangement data (Q12). |
| `business-impact-assessment` | Business impact assessment | archer | (none, results travel as E1/E2) | Archer record id | Business continuity function. |

28 object types. Changes against v0.1 are listed in D9.

### D5 Relationship types and mastership

| Id | From → To | Card. | Master | Rationale |
|---|---|---|---|---|
| `application-supports-capability` | application → business-capability | n:m | leanix | EA maps capabilities. |
| `process-realizes-capability` | business-process → business-capability | n:m | adonis | Process owner decides which capability the process realizes. |
| `process-uses-application` | business-process → application | n:m | adonis | Modeled in process steps (A5). LeanIX Application-to-Business-Context relation is the consumer copy. |
| `application-owned-by-org-unit` | application → organizational-unit | n:m (owner / user role) | leanix | Ownership and usage are documented with the application. |
| `interface-connects-applications` | interface → application (provider, consumer) | n:2 | leanix | Native LeanIX semantics. |
| `interface-transfers-data-object` | interface → data-object | n:m | leanix | Native LeanIX semantics. |
| `application-uses-data-object` | application → data-object | n:m | leanix | CSDM "Uses" information object is the consumer copy. |
| `application-consumes-application-service` | application → application-service | 1:n | servicenow-cmdb | CSDM "Consumes"; created by the service owner (D3). |
| `application-service-depends-on-ci` | application-service → infrastructure-ci | n:m | servicenow-cmdb | Service mapping/Discovery. |
| `ci-instance-of-technology-product` | infrastructure-ci → technology-product | n:1 | servicenow-cmdb | CMDB model reference. |
| `application-uses-technology-product` | application → technology-product | n:m | servicenow-cmdb | Derived in ServiceNow through the chain above (graph rule, 4.2). Planned technology for applications not yet live is part of the initiative's target architecture in LeanIX and not this relationship (D11). |
| `technology-product-in-category` | technology-product → technology-category | n:1 | leanix | Classification is a standards decision (E3). |
| `technology-product-from-vendor` | technology-product → vendor | n:1 | servicenow-cmdb | Model manufacturer/publisher. |
| `business-service-delivered-by-application-service` | business-service → application-service | n:m | servicenow | Service owner. |
| `incident-affects-service` | incident → business-service / application-service | n:m | servicenow | ITSM. |
| `risk-affects-object` | risk → application / business-process / vendor / application-service | n:m | archer | Risk owner. |
| `control-mitigates-risk` | control → risk | n:m | archer | Control owner. |
| `control-embedded-in-process` | control → business-process | n:m | adonis | Process owner places the control in the flow. Archer consumes it to scope testing. |
| `finding-raised-on-object` | finding → control / application / business-process / vendor | n:m | archer | Issues Management. |
| `engagement-covers-vendor-service` | third-party-engagement → vendor, business-service, application | n:m | archer | Third-party risk owner; needed for the DORA register. |
| `initiative-affects-application` | initiative → application (add/change/retire) | n:m | leanix | Architecture impact is an EA statement; Clarity consumes it. |
| `initiative-contributes-to-objective` | initiative → strategic-objective | n:m | clarity | Portfolio management. |
| `initiative-in-portfolio` | initiative → portfolio (and demand → initiative) | n:1 | clarity | Clarity hierarchy. |

23 relationship types.

### D6 Attribute-level exceptions

| # | Object (master) | Attribute(s) | Attribute master | Why |
|---|---|---|---|---|
| E1 | application, data-object (leanix) | Business criticality, protection need (CIA), "supports critical or important function" flag | archer | These are BIA and ISMS results with an accountable risk/continuity owner and an audit trail in Archer. Travels Archer → LeanIX → ServiceNow (D7). |
| E2 | business-process (adonis) | Criticality, RTO, RPO, MTPD | archer | Same BIA. Travels Archer → Adonis and Archer → LeanIX. |
| E3 | technology-product (servicenow-cmdb) | Technology standard status (e.g. approved, tolerated, phase-out) and technology category | leanix | The standards board decides in LeanIX; ServiceNow owns the product record itself. |

Vendor lifecycle dates (end of support) for technology products follow the vendor guidance
(LeanIX reference catalog). Whether that is a fourth exception or not depends on SAM use in
ServiceNow (Q9). Until then they are not an exception: they are part of the technology
product in ServiceNow.

### D7 Integration architecture

- **Direct, key-based, master-to-consumer flows** using native connectors where they
  exist (LeanIX-ServiceNow, Archer-ServiceNow). Custom REST otherwise (Adonis, Clarity).
  Alternative considered: a central MDM hub. Rejected for now. With masters spread over
  six tools a hub adds a seventh system without removing any mastership decision, and
  A11 says none exists. Revisit if an iPaaS is already in place (Q11).
- **One relay is allowed:** E1 criticality goes Archer → LeanIX and reaches ServiceNow
  through the existing LeanIX → ServiceNow application mapping. It does not get its own
  Archer → ServiceNow flow. In LeanIX the field is read-only. The integration file for
  the relay must say that LeanIX only passes the value on and is not its master.
- Default trigger: scheduled (daily) for reference data; event-driven only where an
  operational process waits for it (none in the target vision).
- Deletes are never propagated automatically. Master retirement sets a lifecycle status
  that consumers mirror.

### D8 Target integration flows

Id = file name in `model/integrations/`. All `status: new` until context says otherwise (R7).

| Id | Source → Target | Objects / relationships / exceptions | Dir. | Wave |
|---|---|---|---|---|
| `servicenow-to-leanix-reference-data` | servicenow → leanix | organizational-unit, person, support-group, vendor, location, business-service | push | W0 |
| `leanix-to-servicenow-cmdb-applications` | leanix → servicenow-cmdb | application, business-capability, data-object, technology-category; application-supports-capability, application-uses-data-object, technology-product-in-category; E1 (relay), E3 | push | W1 |
| `servicenow-cmdb-to-leanix-technology` | servicenow-cmdb → leanix | technology-product, application-service; application-consumes-application-service, application-uses-technology-product, technology-product-from-vendor | pull | W1 |
| `leanix-to-adonis-applications` | leanix → adonis | application, business-capability, data-object | push | W2 |
| `adonis-to-leanix-processes` | adonis → leanix | business-process; process-uses-application, process-realizes-capability | push | W2 |
| `servicenow-to-adonis-organization` | servicenow → adonis | organizational-unit, person | push | W2 |
| `adonis-to-servicenow-cmdb-processes` | adonis → servicenow-cmdb | business-process | push | W2 |
| `leanix-to-archer-architecture` | leanix → archer | application, interface, data-object, business-capability; application-owned-by-org-unit, interface-connects-applications | push | W3 |
| `adonis-to-archer-processes` | adonis → archer | business-process, process-role; control-embedded-in-process, process-uses-application | push | W3 |
| `archer-to-leanix-criticality` | archer → leanix | E1, E2; risk, finding, third-party-engagement (references, D12); risk-affects-object, finding-raised-on-object, engagement-covers-vendor-service (Delta 1b) | push | W3 |
| `archer-to-adonis-grc` | archer → adonis | risk, control, policy; control-mitigates-risk (Delta 1c); E2 | push | W3 |
| `servicenow-to-archer-operations` | servicenow → archer | organizational-unit, person, vendor, location, business-service, technology-service, incident; incident-affects-service | push | W3 |
| `servicenow-cmdb-to-archer-services` | servicenow-cmdb → archer | application-service, infrastructure-ci, technology-product; application-consumes-application-service, application-service-depends-on-ci | push | W3 |
| `clarity-to-leanix-initiatives` | clarity → leanix | strategic-objective, portfolio, demand, initiative; initiative-contributes-to-objective, initiative-in-portfolio | push | W4 |
| `leanix-to-clarity-architecture` | leanix → clarity | application, business-capability; initiative-affects-application | push | W4 |
| `clarity-to-archer-initiatives` | clarity → archer | initiative | push | W4 |
| `archer-to-servicenow-findings` | archer → servicenow | finding, third-party-engagement | push | W5 |

`process-uses-application` reaches Archer from its master through `adonis-to-archer-processes`
(add it to that flow's objects), not through LeanIX.

Consumers fed from outside the six tools are marked `external` in the matrix (R4):
Clarity person and organisational unit from HR/IAM (A17), Clarity vendor from ERP (A7),
until Q1 decides otherwise.

### D9 Changes against Georg's v0.1

1. **Technology products move from LeanIX to ServiceNow CMDB.** v0.1 had LeanIX master
   "technology standards". The vendors recommend ServiceNow for IT components (4.2).
   LeanIX keeps the *standard* through exception E3 and the technology category. Net
   effect: the standards decision stays with EA, and the product catalog follows Discovery.
2. **Criticality is split into E1 and E2**, and the route it travels is fixed (D7 relay).
3. **Relationship mastership is explicit** (D1.9, D5). This matters most for
   process-uses-application (Adonis) and application-consumes-application-service (ServiceNow).
4. **People, organisational units and vendors:** ServiceNow is the in-model master,
   but the true origin is external (D1.10). v0.1 said the same implicitly.
5. **Controls:** Archer masters controls. Adonis masters where a control sits in a
   process. v0.1 did not split this.

### D10 Overlapping modules

- ServiceNow Enterprise Architecture/APM: not a master for anything. If licensed, it may
  read the consumer copies of applications and capabilities (A3, Q2).
- ServiceNow SPM (project and demand): not used for investments; Clarity masters them (Q2).
- Clarity Application/Service investment types: allowed only as references keyed by the
  LeanIX or ServiceNow id (A15, Q8).
- Adonis IT System Model and Risk/Control Pools: consumer pools, no creation in Adonis.
- LeanIX Provider: consumer of vendor. LeanIX Organization: consumer of organisational unit.

### D11 Planned vs live technology

For applications that do not run yet (LeanIX lifecycle plan/phase-in), the target
technology lives in LeanIX as part of the initiative's architecture. These are LeanIX
relations scoped to the initiative, not instances of `application-uses-technology-product`.
Once the application service exists in ServiceNow, the derived relationship takes over.
This keeps one master per relationship type.

### D12 GRC references in consumer tools

Delta 1b, 1c. Approved by Georg, 2026-12-10.

- **LeanIX (risk, finding, third-party engagement).** LeanIX v4 has no fact sheet type
  for them (4.1). Creating custom fact sheet types would fight the meta model and invite
  editing outside the master. So LeanIX holds them as **read-only reference fields on the
  fact sheet of the affected object**: Application, Business Context (process), Provider
  (vendor) and Deployment (application service). Each reference is the Archer global id
  plus the few attributes LeanIX needs for its reports, per D1.6. A reference only makes sense together with the object it is about. So the link
  travels with it: `risk-affects-object`, `finding-raised-on-object` and
  `engagement-covers-vendor-service` have LeanIX as consumer and are carried by
  `archer-to-leanix-criticality`. In LeanIX the link is the placement of the reference on
  the fact sheet. It is not a separate relation. Field names are to be confirmed (Q3, A19).
  Alternatives considered: (a) custom Risk fact sheet type. Rejected (fights the meta
  model, second editing surface). (b) Only a deep link to Archer, without ids. Rejected
  (not key-based, R5).
- **LeanIX field pattern (Delta 2a).** LeanIX custom fields are scalar or select only (4.1),
  so "id plus a few attributes" is aggregated per fact sheet, not stored per record. For
  each GRC object type that applies to a fact sheet type, `archer-to-leanix-criticality`
  writes, all fields read-only:
  - one **String** field with the Archer ids of all linked records, as a delimited list of
    Markdown links to the Archer record (key-based, R5; the link is a convenience);
  - a few **aggregate** fields: risk: highest residual rating (Single Select, Archer scale)
    and count of open risks (Integer); finding: count of open findings (Integer) and highest
    open severity (Single Select); third-party engagement: count of active engagements
    (Integer). The integration file may add at most one more aggregate per type if a report
    needs it, and must name it.
  Per-record details (name, owner, status, dates, ratings per record) stay in Archer. The
  placement of the id on the fact sheet is the consumer copy of the link. Fields sit on the
  fact sheet that holds the consumer copy of the "to" object of the link (e.g. engagement
  fields on Provider, Application, and on the fact sheet that holds business service as
  named in `business-service.md`); this does not change any consumer list. Multiple Select is
  not used for ids (its values are a fixed list). Field names stay to be confirmed (Q3).
- **Adonis (control mitigates risk).** Adonis already consumes risks and controls into its
  Risk and Control Pools (D10). Process owners need to see which control covers which risk
  when they place controls (`control-embedded-in-process`). So `control-mitigates-risk`
  has Adonis as consumer, read-only, carried by `archer-to-adonis-grc`. Native: relation
  between Control Pool and Risk Pool objects (unverified, A19).
- **Adonis (business capability and process realizes capability, Delta 2b).** Not a GRC
  reference, but the same consumer-reference question, so it is answered here. ADONIS has no
  standard capability class (4.5). Product Model is rejected (a product is not a capability,
  and it would collide with CSDM 5 digital products, Q7). Cross-Domain Model is rejected (it
  adds no class). Decision:
  - **Primary:** a configured object class "business capability" in a consumer pool, created
    and updated only by `leanix-to-adonis-applications`, read-only, LeanIX id as external key
    (A20). `process-realizes-capability` is a relation from the process (Process Landscape or
    process object) to that class, maintained by the process owner in Adonis.
  - **Fallback** (library cannot be changed, Q14): the consumer copy of business-capability
    is a read-only value list of LeanIX capability ids and names, fed by the same flow, and
    `process-realizes-capability` is a multi-value reference attribute on the process that the
    process owner fills from that list.
  - In both cases the process owner edits the link in Adonis, so **mastership of
    `process-realizes-capability` stays with Adonis** and `adonis-to-leanix-processes` still
    carries it. Only if neither option is possible would the link move to LeanIX (EA maps
    processes to capabilities). That would be a mastership change and needs a new PLAN READY;
    it is not the decision now.
- Not changed: masters of all these objects and relationships stay Archer. No new flow and
  no wave change. `risk-affects-object` does not go to Adonis. Where a risk sits in a
  process is not part of this model.

## 6. Wave plan

Order rule: keys first, then the hinge, then the domains that hang off it. Within each
wave the sequence is: expand (new flow in parallel, read-only), migrate (reconcile, switch
write rights to the master), contract (retire the old feed or manual path).

| Wave | Goal | Integrations introduced | Depends on | Disruption risk and containment |
|---|---|---|---|---|
| **W0 Foundations** | Global keys, read-only rules, shared reference data | `servicenow-to-leanix-reference-data` | none | Low. Additive: new id fields, no existing field changes. Contained by adding fields only and not changing any existing integration. |
| **W1 Application hinge** | LeanIX masters applications and capabilities; ServiceNow masters technology products and services | `leanix-to-servicenow-cmdb-applications`, `servicenow-cmdb-to-leanix-technology` | W0 | **Highest.** ITSM (incidents, changes) references business applications. Contained by: match existing `cmdb_ci_business_app` records by name and owner before the first sync, store both ids; Additive sync mode (no deletes); parallel run until reconciliation report is clean; then make fields read-only in ServiceNow; retire manual maintenance last. Fallback: switch the connector off; ServiceNow records stay as they are. |
| **W2 Process alignment** | Adonis masters processes and the process-application link | `leanix-to-adonis-applications`, `adonis-to-leanix-processes`, `servicenow-to-adonis-organization`, `adonis-to-servicenow-cmdb-processes` | W1 | Medium. Adonis IT System pool objects must be matched to LeanIX ids; unmatched ones are frozen, not deleted. Process publishing is not touched. Fallback: Adonis pool stays as is; LeanIX process contexts stay manual. |
| **W3 Risk and criticality** | Archer consumes the inventory; criticality flows from Archer | `leanix-to-archer-architecture`, `adonis-to-archer-processes`, `archer-to-leanix-criticality`, `archer-to-adonis-grc`, `servicenow-to-archer-operations`, `servicenow-cmdb-to-archer-services` | W1, W2 | Medium to high. Archer assessments reference assets. Re-keying must keep assessment history. Contained by: add global id to existing Archer records, then switch feeds; no record recreated. Criticality is written to LeanIX only after the BIA owner confirms the mapping. Fallback: keep the old Archer asset feeds until the end of the wave. |
| **W4 Portfolio** | Clarity investments visible in LeanIX; architecture impact visible in Clarity | `clarity-to-leanix-initiatives`, `leanix-to-clarity-architecture`, `clarity-to-archer-initiatives` | W1 | Low to medium. Financial reporting in Clarity is not touched; only references are added. Respect budget-cycle freeze (Q13). Can run in parallel with W2/W3. |
| **W5 Contract and extensions** | Retire remaining legacy feeds and duplicate write paths; optional extensions | `archer-to-servicenow-findings` | W1-W4 | Low. Retire only flows whose replacement was live for at least one full cycle. Candidates for extensions: CSDM 5 digital product, value streams, ServiceNow EA/APM read-only use (Q2, Q7). |

Because current integrations are unknown (A8), the waves name retirements in their body
text as "current feeds of <object> into <tool>, if any". Once `context/` lists them, a
later run turns them into integration files with `status: retired`.

## 7. Steps for this run

After approval the Modeler produces the target model. All files follow
`docs/model-conventions.md`; `design_ref` points to the D-section named in each step.

- [ ] **S1 Objects, hinge and core** (`design_ref: design.md#d4-object-types-and-mastership`):
  `model/objects/application.md`, `business-capability.md`, `business-process.md`,
  `technology-product.md`, `application-service.md`, `organizational-unit.md`,
  `person.md`, `vendor.md`, `initiative.md`, `risk.md`, `control.md`.
- [ ] **S2 Objects, remaining** (same ref): `strategic-objective.md`, `portfolio.md`,
  `demand.md`, `process-role.md`, `support-group.md`, `location.md`, `interface.md`,
  `data-object.md`, `technology-category.md`, `infrastructure-ci.md`,
  `business-service.md`, `technology-service.md`, `incident.md`, `policy.md`,
  `finding.md`, `third-party-engagement.md`, `business-impact-assessment.md`.
- [ ] **S3 Relationships** (`design_ref: design.md#d5-relationship-types-and-mastership`):
  one file per row of D5 in `model/relationships/` (23 files).
- [ ] **S4 Mastership matrix** (`design_ref: design.md#d4-object-types-and-mastership`
  and `#d6-attribute-level-exceptions`): `model/mastership/matrix.md` with 28 object
  rows, 3 exception rows (E1-E3), and a second table with the 23 relationships.
- [ ] **S5 Integration flows** (`design_ref: design.md#d8-target-integration-flows`):
  one file per row of D8 in `model/integrations/` (17 files).
- [ ] **S6 Waves** (`design_ref: design.md#6-wave-plan`): `model/waves/wave-0.md` to
  `wave-5.md`.

If the Reviewer or Georg finds the PR too large, S1, S3 (hinge relationships only), S4
and S6 form the first PR and the rest a follow-up run. This is the Lead's call and does
not change the design.

## 8. Open questions

None blocks the vision. "Blocks" names the wave whose detailed design needs the answer.

| # | Question | Owner | Blocks |
|---|---|---|---|
| Q1 | Scope beyond the six tools: are HR, IAM, ERP/procurement and a data catalog in scope as modeled origins, or do they stay external (A7)? Should Clarity get people from ServiceNow or keep its HR feed (A17)? | Georg | W0 (detail), W4 |
| Q2 | Overlapping ServiceNow modules: are ServiceNow Enterprise Architecture/APM or SPM (project, demand) licensed or in use? Any plans? D10 assumes neither masters anything. | Georg, ServiceNow owner | W1, W4 |
| Q3 | Which exports can go into `context/`? Wanted: LeanIX meta model config and fact sheet counts; CMDB class list and CSDM adoption level; Archer applications in use; Adonis model types and IT System pool; Clarity investment types and hierarchy; the list of current integrations (source, target, objects, technology, owner). | Georg, all tool owners | all |
| Q4 | Regulatory drivers: DORA, NIS2, BAIT/ISO 27001 or others? They decide whether E1 needs the "critical or important function" flag and whether third-party engagement must hold the DORA register (A16). | Georg | W3 |
| Q5 | Tool owners per tool (`docs/ownership.md` still says TBD). Needed before W1 starts, because each wave needs a sign-off from the master's and the consumers' owners. | Georg | W1 |
| Q6 | Strategic objectives: confirm Clarity (not LeanIX) as master. The alternative is LeanIX Objective, if strategy is managed by EA. | Georg | W4 |
| Q7 | CSDM 5 digital products and value streams: in the target vision or a later extension (W5)? | Georg | W5 |
| Q8 | Clarity: are the Application or Service investment types used, and does Clarity hold application run costs (A15)? If so, is application cost a fourth attribute exception (Clarity)? | Clarity owner | W4 |
| Q9 | ServiceNow: are SAM/HAM product models maintained, and is Discovery in place (A2, A10)? This decides whether vendor lifecycle dates come from ServiceNow or from the LeanIX reference catalog. | ServiceNow CMDB owner | W1 |
| Q10 | Is the SAP LeanIX ServiceNow integration licensed? It requires the LeanIX Technology Risk and Compliance product (A9). If not, W1 needs a custom integration. | LeanIX owner | W1 |
| Q11 | Is there an integration platform (iPaaS/ESB) that should carry the custom flows (A11)? | Georg, integration team | W2 |
| Q12 | Where do ICT contracts live today: ServiceNow contract management, ERP or Archer? D4 puts contract metadata in Archer third-party engagement. | Archer owner, procurement | W3 |
| Q13 | Freeze periods (budget cycle, year-end, audit) that limit when waves can cut over. | Georg | all |
| Q14 | Adonis: is the application library customised, and can a "business capability" class (consumer pool) with a relation from processes be added (A20)? If not, is a multi-value reference attribute on processes acceptable (D12 fallback)? If neither, `process-realizes-capability` would have to move to LeanIX (needs re-approval). | Adonis owner | W2 |
