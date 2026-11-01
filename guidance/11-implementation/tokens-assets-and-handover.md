---
title: "Tokens, assets and implementation"
guide_id: "ABS-IMP"
version: "0.2.0"
date: "2026-11-01"
source_ids: ["S01", "S02"]
method_status: "Source-constrained editorial synthesis; proposed procedures, not completed research"
related_resource_policy: "Use only the approved connections in RELATED_DOUBLE_FW_RESOURCES.md"
---

# Tokens, assets and implementation

A branding system should expose decisions that can be applied consistently, including supported adaptations and failure states. Separate the brand's intent from a single visual rendering.

## Token roles

Document type roles, colour roles, spacing, boundaries, focus treatments and motion roles. Record approved combinations and constraints. A token such as `text-on-action` needs a supported surface and relevant states; its name alone does not establish readable contrast.

Use semantic roles rather than requiring every product to know the history of a palette name. If a brand colour changes, review the roles and pairings that use it instead of replacing a value everywhere without checking its consequences.

## Asset contracts

Each logo, icon, illustration, photograph and media item needs a purpose, variants, restrictions and review information. Keep context-specific alternatives distinct from general metadata. Record language and script coverage for type assets and caption/description assets for video.

Specify behaviour when a font or image fails to load, when colour or motion is overridden, when text grows and when content is translated. These are normal system states, not optional polish.

## Handover

A design handover should include reading order, control purpose, accessible naming, keyboard behaviour, feedback, responsive treatment and relevant alternative presentations alongside visual specifications. Show failure, loading and recovery states as well as the preferred initial view.

Do not attach a broad accessibility claim to an asset or component and assume every use inherits it. Application context can change its meaning, accessible name, contrast and behaviour. Review the implemented composition.

## Change control

Connect each change to affected tokens, assets, patterns, campaigns and research. Update examples and evaluation records with the same version. Keep previous decisions discoverable so later teams understand why a treatment exists and what evidence would justify changing it.

## Method: map decisions to systems of reuse

Identify the organisation's actual design, asset, content, campaign and publishing systems and who controls them. Locate where type roles, colour pairs, image choices, alternatives, captions and interaction patterns are selected. A guidance document has limited effect if the ordinary template encourages a conflicting treatment.

Map each recurring decision to a reusable control: a semantic token, approved pattern, contextual content field, asset variant, supplier deliverable or review task. Prefer improving existing systems to creating a disconnected accessibility catalogue. Record what is proposed, configured, implemented and verified; do not claim an integration exists because a specification was written.

## Method: define a contract with dependencies

A type token needs its role, permitted setting and adaptation behaviour. A colour role needs approved adjacent surfaces and states. An image asset needs purpose, variants and contextual review. A component needs semantics, naming, input behaviour, feedback and responsive states. Treat these relationships as part of the contract rather than optional notes.

Keep the source of truth explicit and versioned. A campaign-specific copy of a palette can drift from the design system, while a content template can continue using an obsolete component. Identify how updates reach dependent assets and how local variations are recorded and reviewed.

Do not encode approval as a permanent boolean without scope. Record the version, application, environment, evidence and limitations to which approval applies. An approved icon used for a new action needs naming and meaning review even if the underlying vector file is unchanged.

## Method: build quality into commissioning and delivery

Include accessible outputs, editable source material, language coverage, alternatives, permitted use and remediation responsibilities in the initial brief. Give suppliers realistic examples of the expected variants and evidence. A broad promise to supply “accessible branding” is less useful than specific reviewable deliverables.

During production, review representative complex and high-consequence applications early. Resolve systemic problems in patterns before duplicating them across a campaign. Reserve time for actual published preview checks: content import, cropping, player behaviour and theme changes can introduce defects after asset approval.

At handover, supply the relevant records and known limitations. Explain how to use variants, what triggers re-review and who owns corrections. Do not shift responsibility to a brand manager by presenting a large folder of assets with an unqualified accessibility claim.

## Method: control change and monitor drift

Assess the affected roles, assets, content, scripts, themes and journeys before changing a shared token or rule. Use targeted regression checks on dependent applications and retain a migration or recovery plan proportionate to the impact. If the change solves one barrier but creates another, keep both findings visible.

Review recurring exceptions and local workarounds. They may show that the system lacks a necessary variant or that its instructions are unclear. Resolve the underlying pattern rather than repeatedly asking each team to repair the same issue after publication.

## Outcomes and deliverables

The intended outcome is a repeatable delivery system in which accessible practice is the ordinary route and meaningful exceptions are visible. Produce the system/dependency map, contract records, supplier expectations, tested examples, change history and owners. An organisation should be able to trace a published treatment back to a decision and evidence without maintaining duplicate full-length manuals.

## Tests

| ID | Method and procedure | Expected result |
| --- | --- | --- |
| IMP-01 | Process review: select recurring guidance decisions and trace where ordinary tools enforce or prompt them. | Each decision has an effective integration point and accountable owner; gaps are explicit. |
| IMP-02 | Contract review: inspect a token, asset and component for role, dependencies, variants and test scope. | Records explain correct use rather than asserting blanket approval. |
| IMP-03 | Supplier acceptance: compare actual deliverables and published examples against the agreed brief. | Accessible content, editable assets, alternatives and correction responsibilities are demonstrable. |
| IMP-04 | Regression exercise: change a shared role in a controlled preview and inspect affected applications. | Dependencies trigger proportionate review before propagation. |
| IMP-05 | Reuse test: ask a team member to build a representative application using the ordinary system and instructions. | The expected accessible treatment is discoverable and repeatable without an undocumented workaround. |
| IMP-06 | Drift review: sample live content against current approved contracts. | Stale templates, inappropriate variants and local inconsistencies become corrective work with owners. |
