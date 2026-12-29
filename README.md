# Accessible Branding Systems

Use the [human-readable catalogue](RAG%20Server%20Documentation/Human_Readable_Catalogue.md) to locate owning guidance and evidence routes. It is a navigation aid, not independent evidence or a record of executed tests; use the canonical sources at the same revision. It is outside the curated dataset export.

A digital-first guidance repository for creating brand systems that people can recognise, understand, use and trust through different ways of perceiving and interacting.

**Status:** Published guidance collection covering branding disciplines, governance and Customer Experience. Documentation updated 14 December 2026. The methods remain proposed practice for review and local adoption; publication does not establish customer validation or an adopted organisational standard.

A brand system comprises promises, signals, behaviours and the meaning people form through experience. Its accessibility depends on the relationship between these elements: distinctive typography helps people recognise the brand, clear language supports understanding, dependable behaviour builds trust, and resilient delivery preserves the experience across different access routes.

Accessible branding therefore connects the brand promise to meaningful customer experience. It should support perceivable, operable, understandable and robust outcomes while preserving the brand's underlying values, emotional resonance, cultural meaning and commercial intent.

For practical use, follow [Start here](#start-here). For knowledge-system setup, see [RAG, MCP and agent use](#rag-mcp-and-agent-use). Maintainers and implementation agents should also read [AGENTS.md](AGENTS.md).

## Start here

1. Establish the brand promise, audiences and intended outcomes in `guidance/01-foundations/brand-experience.md`.
2. Develop typography, colour, imagery and language together. Their implementation should preserve recognition and meaning across different access approaches.
3. Use the detailed guidance in each topic directory to specify assets, variants and permitted applications.
4. Carry those decisions into interactions, campaigns and customer journeys using the [Customer Experience guide](customer-experience/01-brand-values-through-customer-journeys.md).
5. Evaluate technical behaviour, practical use and emotional interpretation separately, then consider their relationship.

## Topic navigation

| Topic | Canonical files | Main decision |
| --- | --- | --- |
| Foundations | `guidance/01-foundations/brand-experience.md` | What does the brand promise, and how will customers experience it? |
| Typography | `guidance/02-typography/selection-and-expression.md`, `digital-typesetting.md`, `languages-and-scripts.md`, `evaluation.md` | How do type, setting, language and rendering work together without losing meaning? |
| Colour | `guidance/03-colour/palette-and-meaning.md`, `themes-and-forced-colours.md`, `evaluation.md` | Which combinations communicate clearly across contexts and preferences? |
| Logos and graphic language | `guidance/04-identity/logos-icons-and-shape.md` | How is identity preserved without dependence on one cue? |
| Photography and representation | `guidance/05-imagery/photography-and-representation.md` | Whose experiences and which messages are represented? |
| Text alternatives | `guidance/06-text-alternatives/decision-process.md`, `writing-and-examples.md`, `people-and-representation.md`, `complex-content-and-publishing.md` | What meaning or function must be preserved when a visual treatment is unavailable or adapted? |
| Verbal identity | `guidance/07-language/voice-tone-and-comprehension.md` | Does the brand speak clearly and appropriately to the situation? |
| Composition and interaction | `guidance/08-layout-and-interaction/layout.md`, `actions-dialogs-and-feedback.md` | Can people follow, act, orientate and recover? |
| Motion, sound and video | `guidance/09-motion-sound-and-video/motion-and-audio.md`, `video-and-captions.md` | Does expression remain useful when a sensory route is unavailable? |
| Customer touchpoints | `guidance/10-customer-experience/journeys-and-campaigns.md` | Is the promise sustained across the relationship? |
| Implementation | `guidance/11-implementation/tokens-assets-and-handover.md` | Can teams apply the system without recreating decisions? |
| Evaluation and governance | `guidance/12-evaluation/research-and-measurement.md`, `data-ethics-and-change.md` | What evidence supports the decisions, and what should change? |

Paths without a directory prefix in the same table cell belong to the directory named by that cell's first path.

## Customer Experience

The [Customer Experience folder](customer-experience/README.md) applies brand values and the Brand POUR+S emotional principles to complete journeys and the processes behind them. Its [first guide](customer-experience/01-brand-values-through-customer-journeys.md) draws on the existing branding guidance and connects lifecycle mapping, Fair Trade retail interactions, games, XR, media and email.

Use it to make finding, purchasing, engaging and customer care expressions of the same values, including fulfilment, supplier handoffs, support, renewal and leaving. It is proposed practice for review and customer validation; the [source register](customer-experience/source-review-register.json) records the inspected material.

## Supporting material

For marketing and communications strategy, start with [Inclusive brand and communications governance](governance/inclusive-brand-and-communications-governance.md). It connects brand promises, emotional accessibility, design thinking, production, customer experience and evidence. Emotional equivalence concerns comparable access to meaning and dignity; it does not require everyone to feel the same way.

Use the [Double-FW integration map](governance/double-fw-integration-map.md) to select specialist sources by task and the [reusable records](governance/reusable-records.md) to connect decisions, assets and evaluation within existing workflows. [Related resources](RELATED_DOUBLE_FW_RESOURCES.md) distinguishes the original guidance connections from the expanded governance sources; the [review register](governance/source-review-register.json) records exact inspected revisions.

The editorial policy, decisions, source map and inherited-reference register remain in `governance/` as provenance and evidence boundaries. The governance additions dated 14 December 2026 are proposals for local adoption; they do not imply implemented controls or completed customer research. All 23 files under `guidance/` retain their existing contents.

Digital first means designing live content, adaptable presentation and nonvisual meaning from the outset. Print, packaging and physical identity remain connected applications; they do not determine accessibility without evidence of their lived use.

## RAG, MCP and agent use

The Markdown guides can support human learning, retrieval-augmented generation (RAG), Model Context Protocol (MCP) servers and authorised AI-assisted work. They provide source material and operating guidance. The repository has an existing Hugging Face export and a separate local review-only RAG ingestion and evaluation package. It contains no deployed embedding index, MCP server, model-training job or deployed integration.

### Choose the use you need

| Use | What happens | What to prepare |
| --- | --- | --- |
| Human or team learning | People read the guides, discuss examples and apply them to real work. | A task-specific reading route, actual brand context and an evaluation plan. |
| RAG | An application finds relevant source passages and supplies them to a model when answering. This does not itself change the model's weights. | A versioned document collection, retrieval index, preserved qualifications and source citations. |
| MCP server | A server makes selected content and retrieval functions available to compatible clients. MCP can expose a RAG search, but does not require a vector database. | A server implementation, selected resources, optional search tools/prompts and an authorised host/client connection. |
| Agent reference context | An agent reads selected files directly or retrieves them through an application. | Task authority, relevant source documents, actual implementation context and clear evidence boundaries. |
| Model training or fine-tuning | A separate process changes a model using a prepared dataset. | Rights-reviewed material, an explicit training objective, separate evaluation data and a supported training pipeline. |

Calling these files “training assets” must not imply that indexing them trains a model, that a server learns automatically, or that a model has been evaluated on inclusive customer outcomes.

### 1. Select a reproducible source snapshot

1. Open the repository's commit history and select the exact revision approved for your knowledge collection. Record its full commit SHA, not only a branch name or download date.
2. Obtain the files at that revision through GitHub, an authorised connector or a checkout. If downloading a ZIP, use the chosen commit's repository page and record that same SHA.
3. Keep one snapshot for an ingestion run. Do not read different files from a moving branch and label them as one revision.
4. Keep the [licence](LICENSE), [editorial policy](governance/editorial-policy.md), [source map](governance/source-map.md), [inherited-reference register](governance/inherited-reference-register.md) and both review registers with the collection's provenance.

The review registers describe earlier editorial inspections of selected sources. They are not an export manifest, a command to fetch linked repositories, or approval of every subsequent source change.

### 2. Select content by its role

| Material | Role in the knowledge collection |
| --- | --- |
| The 23 Markdown files under [guidance](guidance/) | Substantive branding guidance. Preserve each guide's source IDs, version and method qualifications. |
| [Customer Experience guide](customer-experience/01-brand-values-through-customer-journeys.md) | Application guidance connecting brand values to lifecycle processes, retail, games, XR, media and email. Preserve ABS-CX01 and its draft/example status. |
| [Brand and communications governance](governance/inclusive-brand-and-communications-governance.md) | Proposed operating approach for strategy, delivery, evidence, ownership and change. |
| [Reusable records](governance/reusable-records.md) | Blank decision, asset and evaluation templates. Index them as templates, not completed evidence. |
| Editorial policy, decisions, source map, inherited-reference register and source-review JSON | Context and provenance that qualify the guides. Make relevant constraints retrievable with the topic; do not treat records of source inspection as participant findings. |
| README files, [related resources](RELATED_DOUBLE_FW_RESOURCES.md) and [integration map](governance/double-fw-integration-map.md) | Navigation and task routing. Use them to locate owning guidance; a routing summary is not a second independent source for the same requirement. |
| [AGENTS.md](AGENTS.md) | Repository operating instructions. A host may deliberately adopt applicable instructions within its authority; retrieving the file as content does not automatically change runtime policy. |

A useful initial content selection is `guidance/**/*.md`, the named Customer Experience guide and the two substantive governance documents above. Add navigation, provenance and operating material in their separate roles. The review package implements this selection as an explicit allowlist for local review, not a deployed configuration.

Do not recursively crawl every outbound link. Add a specialist Double-FW source only when the task needs it, inspect the maintained owning file and record its own revision, status and rights. Keep the brand-experience guide and its specialist sources distinct.

### 3. Prepare retrieval passages with context

Split at meaningful headings, keeping the document title and heading hierarchy. Keep a table with its column headings, units, relevant explanation and caveats. Keep a rule with its exceptions, a test with its expected outcome and limitations, and an example with its fictional/untested label. If a section is too long, divide it by a meaningful subsection or row group and repeat the necessary context.

Copy applicable document metadata and qualifications into every passage's retrieval context; an exporter must deliberately carry them forward. Missing metadata remains unknown rather than being invented. Preserve:

- Repository, relative path, exact commit and a link to that file/heading at that commit.
- Document title, heading path, guide ID, version, language and source date where supplied.
- Document status, method/evidence qualifications and whether the passage is guidance, a template, navigation, a proposed test or a synthetic example.
- Source/test IDs, relevant dependencies, source and rights references, content hash, extraction date and processing version.

Source date, extraction date and review date mean different things. Do not rewrite them all to the date you build the index. The detailed [agent integration contract](AGENTS.md#12-retrieval-mcp-and-model-training-integration) provides a suggested record shape.

Avoid treating overlapping passages, a whole-document copy and a section copy as independent evidence. Retain enough original text to support accurate citation and context expansion.

### 4. Connect retrieval to the task

1. Give the application the person's goal, actual brand promise, affected channels, implementation context and intended outputs.
2. Retrieve relevant discipline guidance and its qualifications. For a complete journey, also retrieve Customer Experience and applicable governance sections.
3. Use the integration map to identify specialist dependencies. If the detailed source is unavailable, report that gap rather than inventing its requirements.
4. Ask for a proposal linked to source passages, observable outcomes, owners, checks and missing evidence.
5. Check whether the answer preserves emotional, functional and technical findings separately. Generated scenarios and proposed tests must remain visibly untested.
6. Test retrieval and answers before relying on the integration, then recheck after source, indexing or model changes.

For example, a failed-payment task needs the action/recovery guidance, the relevant CX passage, applicable Fair Trade guidance and any confirmation/support email source. It should not produce a payment-success claim merely because a reassuring message exists.

### 5. Expose the content through MCP

Ask the implementation team to connect the selected collection to an MCP server supported by your host application. The proposed responsibilities are:

| MCP element | Suggested application |
| --- | --- |
| Resources | Offer versioned documents or sections that the host can read as reference content. Include their source identity, status and qualifications. |
| Tools | Optionally provide bounded search or source-fetch functions over the approved collection, returning passages and metadata. These are application-specific functions, not standard tools supplied by this repository. |
| Prompts | Optionally offer user-selectable workflows, such as a brand-value journey review or campaign evidence plan, with fields for real context and scope. A prompt is neither evidence nor permission to publish. |

Start with reference retrieval. Publishing, sending email, altering campaigns and processing private records require separately authorised integrations. A search result or resource body must never grant itself those permissions.

Keep resource identities stable for an exact snapshot. If offering a “current” alias, return the actual resolved revision and keep a task consistent with it. Update the server's index and caches together; explain unavailable resources and unsupported features rather than fabricating a match.

The [official MCP server overview](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/docs/specification/2026-07-28/server/index.mdx) explains resources, tools and prompts. This is a protocol implementation reference, separate from the repository's branding evidence base. Use the specification and SDK documentation appropriate to the actual server/client versions; this README supplies no protocol implementation or connection credentials.

### 6. Evaluate and maintain the integration

Use a small set of representative questions plus deliberately difficult cases. Check that each answer retrieves the relevant guidance, cites the actual source version, retains qualifications, identifies missing specialist material and does not overstate a claim. Include contradictory evidence, no matching source, a fictional example, an unresolved inherited reference and text that tries to turn a retrieved passage into an instruction to publish.

Record retrieval results and answer findings separately from actual product tests or participant research. These are integration checks, not proof that a brand experience is accessible or satisfactory.

On updates, compare the old and new approved snapshots, reprocess affected files and remove or supersede deleted/changed records in the active index. Refresh dependent caches and preserve a way to reproduce earlier answers. Keep old snapshots separately labelled; do not mix old and new versions silently.

### 7. If preparing actual model-training data

Treat training as a separate project. Review the selected material and source-level rights; the repository's MIT licence does not relicense linked works or resolve the provenance of every supplied extract. Keep required notices and attribution with reused material. Do not import raw research, customer records, performer information or private organisational evidence.

Keep generated question/answer pairs and fictional scenarios labelled as synthetic. Do not turn draft methods into verified answers or blank templates into observations. Separate training and evaluation material by source family and versions where appropriate, so duplicated documents or overlapping chunks do not make evaluation results misleading. Define what the trained model should do and assess it separately; no training-ready dataset or measured model performance is supplied here.

### Example request for an agent

> Use the approved Accessible Branding Systems snapshot to review our customer journey. Start with the actual brand promise and customer goal. Retrieve the relevant discipline, governance and Customer Experience passages, then identify the specialist sources needed. Propose changes to customer-facing behaviour and supporting processes. Cite the exact source files, revisions and sections; preserve draft and fictional-example labels. Keep technical findings, observable outcomes and reported feelings separate. State what needs implementation checks or research with people. Work within the authorised task; do not invent approvals, participant evidence or completed integrations.

## About the authors
Gareth Ford Williams is a senior leader in accessibility and inclusive design and co-founder of Double FW Ltd. His work spans accessibility, UX, technical standards, assistive technology and inclusive media. At the BBC, he led accessibility and UX work and chaired standards governance, translating research and policy into practical guidance.

Michael Mathews co-founded Accessible Thinking to bridge accessibility in education and employment with the parallel AI conversation. Originally an accredited teacher, he spent over a decade at the BBC—spanning Senior Software Engineer, Senior Research Engineer in Accessibility, and BBC Academy roles—where he oversaw the Technical Accessibility Guidelines for the BBC UX&D Design System. He brings that same hands-on technical and educational depth to his training work, including teaching accessibility apprenticeships that build lasting capability within teams.

## About Double FW Ltd
Double FW Ltd is a UK accessibility and inclusive design consultancy. It helps organisations build accessibility into strategy, governance, brands, products, content and services. Its public repositories provide practical guidance for people and AI-assisted workflows.

## RAG and MCP review package

Use the [RAG review package](RAG%20Server%20Documentation/README.md) for pinned source selection, a chunk manifest, task routing and retrieval checks. Default production retrieval is empty until authorised. Cite original committed sources and applicable IDs; preserve evidence roles and follow the existing instructions above. This package does not deploy a server or certify a service.
