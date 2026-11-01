---
title: "Composition, hierarchy and orientation"
guide_id: "ABS-LAY"
version: "0.2.0"
date: "2026-11-01"
source_ids: ["S01", "G06"]
method_status: "Source-constrained editorial synthesis; proposed procedures, not completed research"
related_resource_policy: "Use only the approved connections in RELATED_DOUBLE_FW_RESOURCES.md"
---

# Composition, hierarchy and orientation

Digital composition should work as both a visual arrangement and a meaningful sequence. Define the relationships, reading order, interactive order and grouping before using placement as a brand device.

A screen reader's content navigation and keyboard focus movement are related but distinct. Not every piece of content is a tab stop. Annotate headings, reading order and interactive focus separately so a striking layout does not produce a confusing nonvisual sequence.

## Adapt composition

Use responsive layouts that preserve meaning when content wraps, enlarges or changes language. Keep related labels, actions and feedback sufficiently close to support magnification. Avoid large empty spaces or distant status messages that require excessive panning to understand a local action.

The source layout guidance includes checks at an equivalent width of 320 CSS pixels and at 400% zoom. Evaluate usable reflow and content availability in those conditions. Content such as tables and maps may need two-dimensional treatment, but it should not force the whole page into an unusable layout.

Maintain hierarchy through meaningful structure as well as size, position and colour. A visually prominent campaign line is not automatically the correct page heading, and a visual card arrangement should not reorder the underlying message arbitrarily.

## Orientation across the brand estate

Identify the organisation, product or sub-brand and current context through more than one cue. Naming, shape, headings and consistent navigation can preserve orientation when colour or imagery is unavailable. Do not make “choose the blue product” the only way to distinguish related services.

**Inherited references:** WCAG SC 2.4.3 Focus Order, SC 1.3.2 Meaningful Sequence and SC 1.4.10 Reflow. The supplied layout guide labels the first two as Level AA. This package retains the identifiers without endorsing those inherited level labels; see the reference register.

## Method: create a semantic composition plan

Identify the page's purpose, major content groups, headings, descriptions, actions and feedback before choosing an expressive arrangement. Write a logical sequence that works when the composition is encountered linearly. Then design the visual relationships so they reinforce that structure.

Annotate content reading order separately from interactive focus order. Content can be navigated through structure without every item becoming focusable. Do not create extra focus stops simply to imitate the visual path; this can make navigation unnecessarily laborious. Conversely, do not assume a visually grouped card communicates its relationships automatically to assistive technology.

Review the plan with representative content and language expansion. A composition that works for a short placeholder may fail when a real heading wraps or a term contains a longer word. Plan where related help, terms and feedback belong so adaptation does not separate them from the decisions they explain.

## Method: evaluate responsive composition as a meaning change

At relevant viewport and zoom conditions, examine more than whether boxes fit. Ask whether the hierarchy still directs attention appropriately, whether the reading sequence preserves the narrative and whether essential conditions remain close to the choice they qualify.

Use the inherited reflow checks already specified above. Inspect mixed layouts with two-dimensional content separately so a chart or table does not force the entire page into horizontal movement. Where a component requires a particular spatial arrangement, identify the supported alternative route and test its practical use.

Test page orientation and device conditions relevant to the project without assuming all customers hold devices in the same way. Flexible content should retain the same purpose and operation even when the visual arrangement changes. A desktop-only sign-off is insufficient evidence for a mobile campaign template.

## Method: design for a restricted field of view

Use magnification to inspect local relationships. Can the customer see the relevant label, input and help without excessive panning? When an action changes status, does the feedback remain discoverable and available? A distant toast may be technically present yet practically missed.

Keep related content together without crowding it. Review sticky headers, floating controls and promotional panels that can consume a large part of the magnified or narrow view. Avoid full-screen motion that changes the position of content without a clear continuation route.

Support orientation through names, headings, consistent groups and predictable navigation as well as visual placement. A product-family identity should not depend on remembering that one service was on the left or had a particular colour.

## Outcomes and deliverables

Retain the annotated content/focus plan, responsive examples and component limitations with the design handover. Intended outcomes are predictable navigation, coherent narrative and practical access to related information through different presentations. An attractive screenshot demonstrates only one rendering; the deliverable needs behaviour and structure.

## Tests

| ID | Method and procedure | Expected result |
| --- | --- | --- |
| LAY-01 | Structure review: compare visible hierarchy, underlying content order and heading relationships. | Sequence preserves meaning and useful grouping without visual placement alone. |
| LAY-02 | Keyboard task: follow interactive focus through the primary task in each relevant layout. | Focus is discoverable, logical and not diverted through unnecessary content stops. |
| LAY-03 | Manual/rendered: apply inherited narrow-view and zoom checks with realistic long content. | Essential information and actions remain available with appropriate reflow. |
| LAY-04 | Magnification task: find help, act, locate feedback and recover from an error. | Related information is practically discoverable without unreasonable panning or lost context. |
| LAY-05 | Responsive/content regression: translate or lengthen a representative heading, label and condition. | Relationships, hierarchy and next steps remain coherent when content changes. |

Record the actual environment and task scope. These checks do not establish comprehension or emotional resonance without appropriate customer evidence.
