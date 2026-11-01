---
title: "Colour: themes and user overrides"
guide_id: "ABS-THM"
version: "0.2.0"
date: "2026-11-01"
source_ids: ["S01", "G09"]
method_status: "Source-constrained editorial synthesis; proposed procedures, not completed research"
related_resource_policy: "Use only the approved connections in RELATED_DOUBLE_FW_RESOURCES.md"
---

# Colour: themes and user overrides

Some customers need strong contrast to distinguish content; others experience discomfort from glare or large bright areas. Design for these differences through suitable defaults, supported themes and compatibility with personal settings. Do not assume that either maximum contrast or a dark presentation is universally comfortable.

## Light and dark presentations

Develop light and dark treatments as coherent systems rather than reversing every colour mechanically. Review text, surfaces, boundaries, imagery, identity marks and interactive states in each. A suitable paragraph pairing does not prove that fine icons or text over photography remain readable.

Preserve the same content, functions and naming between presentations. If a person changes theme, the service should not lose an offer condition, a visible control or a meaningful status. Personal preference should not become a diagnosis or a condition for receiving an alternative.

## Forced colours

User-selected forced-colour settings can replace authored colours and remove backgrounds or shadows. Test real supported combinations rather than assuming each implementation behaves identically.

Do not implement an essential icon, selected state or boundary solely as a background or shadow that can disappear. Use a structure that remains identifiable when these treatments are absent. For example, a component border can preserve a shape whose usual fill is removed; inspect the result rather than assuming the border alone solves every state.

Review logos and vector graphics carefully. Hard-coded fills may behave differently from surrounding text. A pale icon that depended on a dark background may disappear when the background changes. Supply a robust asset or implementation variant and document why it is needed.

## Change responsibility

User adjustment is a supported use of the brand. Preserve meaning through naming, shape, structure and behaviour when the exact palette is unavailable. Do not override the user's colours merely to reproduce the preferred campaign appearance.

This topic inherits practical forced-colour and light-sensitivity guidance. It introduces no additional WCAG criterion.

## Method: define semantic theme roles

Start from content and component roles rather than a list of colours to invert. Specify which surfaces contain which text, how boundaries are identified and how actions, selection and feedback appear. Map the same role into each supported presentation while preserving function and hierarchy.

Review photographs, illustrations and marks against each surface. Some assets need an alternate treatment or a stable surrounding area; others can adapt through implementation. Record the reason for a variant so later publishers do not select the wrong one solely because it looks attractive in an asset preview.

A dark treatment is not automatically low-glare or comfortable, and a light treatment is not automatically more readable. Inspect large bright areas, very fine strokes and strong local contrasts with the relevant users and contexts. Offer suitable choice without making a medical claim about which theme a person should use.

## Method: inspect loss of authored styling

Test the application in supported forced-colour environments and identify what is replaced, retained or removed. Backgrounds, shadows, borders, vector fills and embedded images can behave differently. Inspect the rendered result rather than applying one universal assumption to every format.

Begin with core tasks: find a product, identify selection, follow a link, locate focus, understand an error and complete an action. Then inspect expressive elements. When a control boundary disappears, correct the structure or treatment; do not simply switch off the user's presentation globally.

If preserving an individual asset requires a special treatment, document its scope and test adjacent content. A preserved logo should not leave the surrounding navigation invisible. Essential information must not depend on a background image or colour that may be absent.

## Method: govern theme parity

Keep content and capabilities aligned between themes. Whenever a new state or component is added, review its theme variants together. A release that adds an error indicator only to the default theme creates a functional gap even if all existing screens still look correct.

If preferences are remembered, explain the scope of that choice and handle it according to the approved data policy. Do not treat the choice as evidence of a diagnosis or use it for advertising segmentation. User overrides should continue to work even when the service provides its own theme control.

## Outcomes and deliverables

Produce a semantic role map, asset-variant rules and a coverage record of supported themes and forced-colour conditions. Identify tested devices and settings; untested environments remain unknown. The intended outcome is retained meaning, orientation and operation with a comfortable available presentation, not pixel equivalence between themes.

## Tests

| ID | Method and procedure | Expected result |
| --- | --- | --- |
| THM-01 | Manual/task: complete the same core tasks in each supported theme. | The same information, choices and recovery routes remain available. |
| THM-02 | Manual/rendered: enable supported forced colours and inspect boundaries, focus, links, selection, status and icons. | Important states remain identifiable and operable without reliance on removed backgrounds or shadows. |
| THM-03 | Assisted technical/manual: inspect vector fills, image variants and surrounding text in each presentation. | Identity and essential graphics remain perceivable; special handling is limited and justified. |
| THM-04 | Manual: change theme during a task, where the product supports it, and continue. | Meaningful state, entered content and focus/context are preserved appropriately. |
| THM-05 | Process review: add a representative new component state and trace its theme coverage. | Theme review is part of ordinary component delivery, with missing variants identified before release. |
| THM-06 | Research: observe reading and navigation in relevant lighting and preference conditions. | Evidence of comfort and practical use supplements technical checks; no universal theme preference is asserted. |
