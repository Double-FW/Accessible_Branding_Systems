---
title: "Typography: digital setting and adaptation"
guide_id: "ABS-TSET"
version: "0.2.0"
date: "2026-11-01"
source_ids: ["S01", "S03", "G11"]
method_status: "Source-constrained editorial synthesis; proposed procedures, not completed research"
related_resource_policy: "Use only the approved connections in RELATED_DOUBLE_FW_RESOURCES.md"
---

# Typography: digital setting and adaptation

## Build a flexible type system

Document digital type sizes using relative units such as `rem` and `em`. Explain the intended hierarchy and reading roles alongside the values. Avoid assuming a particular browser default when explaining how the scale works; the user's settings are part of the environment.

Choose line height, line length, paragraph spacing, weight and alignment together. A setting suitable for a headline should not automatically become the setting for instructions or paragraphs. Related content should remain visibly grouped without crowding individual lines or making hierarchy depend on size alone.

Tracking can help a tightly spaced treatment in some contexts, but it is not a universal remedy. Consider visual crowding and ambiguous combinations such as `rn`. Preserve the script's normal relationships and joining behaviour. Do not apply a fixed Latin letter-spacing rule to every script or assume that increasing spacing always improves reading.

## Preserve the complete message

Text containers should adapt to enlarged content, wrapping and changed font metrics. Avoid fixed-height cards, inflexible navigation labels and text pinned to graphical paths when those choices cause clipping or overlap. If truncation is necessary, provide a discoverable way to obtain the complete content; an ellipsis by itself is insufficient.

The supplied digital guidance includes the following existing checks:

| Adjustment | Check |
| --- | --- |
| Text enlargement | At 200%, content is still readable, available and usable without clipping or overlap. |
| Line height | Test an override of 1.5 times the font size. |
| Paragraph spacing | Test an override of 2 times the font size. |
| Letter spacing | Test an override of 0.12 times the font size where the script supports it. |
| Word spacing | Test an override of 0.16 times the font size where the script supports it. |

The spacing values are resilience checks for user adjustment, not prescribed default typography. Test the applicable adjustments together, and inspect real content and controls.

**Inherited references:** WCAG SC 1.4.4 Resize Text, Level AA; SC 1.4.12 Text Spacing, Level AA. These references already occur in the supplied typography guidance.

## Treat fallback as a designed state

Specify a fallback sequence for the supported environments and scripts. Test it with the brand font unavailable, not only after a successful font load. Check line wrapping, headings, navigation, numeric content, weights, symbols and character coverage.

Do not assume a named system font exists everywhere or that its mere availability establishes accessibility. Evaluate the actual rendered fallback, including mixed-font words caused by missing characters. A fallback should preserve readable content and usable layout even when its visual personality differs from the preferred font.

## Respect user choices

People may override family, size, spacing and colours. The implementation should tolerate those changes without hiding content or breaking controls. A built-in font switcher may be useful in a particular product, but it does not replace compatibility with ordinary browser and assistive-technology adjustments.

Use live text for meaningful content wherever practical. Styling text in an image removes many forms of adaptation, copying, translation and reading support. Keep justified graphical text cases, such as identity marks, within the image and text-alternative guidance.

## Method: specify behaviour alongside typographic values

For each type role, document the content it carries, the space it may occupy, its wrapping behaviour and how it interacts with adjacent controls. Specify what happens when a heading becomes several lines, a label is translated, a user increases text size or the preferred font fails. Include these states in design examples rather than leaving implementers to infer them.

Separate the hierarchy from a single screen size. An expressive heading may reduce or wrap differently on a narrow viewport while remaining the heading. Do not use absolute positioning or fixed-height boxes to preserve a particular screenshot at the expense of the message. Controls need space for their complete labels and any meaningful states.

## Method: test adaptation as a sequence of customer actions

Start with a baseline task such as comparing two offers or completing a short form. Change text size, then applicable spacing, then font family, checking both individual settings and meaningful combinations. Inspect the complete task after each change. A page may look acceptable at the top while its confirmation button is clipped further down.

Record the starting browser settings and the method used to adjust text. Text enlargement and page zoom are related but different conditions; do not report one as proof of the other. Use the inherited typography values already stated above for applicable resilience checks. Reflow checks belong with the layout guidance and can be combined in an application review without creating new standards references.

Test dense areas especially carefully: tabs, navigation, alerts, card headers, captions, tables, sticky elements and components with fixed icons. Check whether text obscures a control, pushes it off-screen, becomes unreadable against an unexpected surface or loses its association with help and errors.

## Method: manage fallback and loading states

Force a representative font-unavailable state using an appropriate local test environment. Verify that content remains visible, meaningful and operable. Compare the fallback's width and height effects with the expected layout, including late changes when the intended font becomes available.

Check names, symbols and mixed-script strings separately. An apparently successful fallback can still create one inconsistent or missing character inside a word. Record supported weights and what happens when a requested weight is unavailable. Do not approve a fallback solely because it belongs to a familiar category.

When users substitute their own font, preserve the content and hierarchy even if the visual character changes. This is a legitimate customer presentation. Brand coherence should also come from naming, tone, structure and reliable behaviour.

## Outcomes and implementation record

The target outcome is adaptable reading without loss of meaning, controls or relationships. The technical result should describe the tested settings and components; it cannot establish a universal comfortable size. Record the type role, size and spacing tokens, container behaviour, script conditions, fallback sequence, test method and any unresolved edge cases.

Automated layout checks can flag overflow or missing text in selected conditions. They may miss visually obscured characters, poor grouping or uncomfortable reading. Use rendered inspection and task checks alongside them. A screenshot comparison against a single approved appearance should not reject a legitimate user-adjusted presentation merely because it differs visually.

## Tests

| ID | Method and procedure | Expected result |
| --- | --- | --- |
| TSET-01 | Manual/rendered: apply the inherited text-enlargement check to representative pages and complete the baseline task. | Essential text and controls remain available without clipping, overlap or loss of association. |
| TSET-02 | Manual/rendered: apply the applicable inherited spacing overrides together and inspect dense components and long text. | The message remains complete and usable; script-inappropriate overrides are identified rather than forced. |
| TSET-03 | Assisted technical: prevent the preferred font loading and inspect the corpus, layout and controls. | Supported fallback displays required content and preserves operation; missing glyphs and unstable areas are recorded. |
| TSET-04 | Manual: substitute a user font and revisit navigation, help, errors and confirmation. | Font substitution does not remove information or block completion. |
| TSET-05 | Manual/task: activate any truncation treatment using supported input methods. | The full text is discoverable and obtainable without relying on pointer hover alone. |
| TSET-06 | Process review: trace the tested settings to reusable template and token definitions. | Approved resilience is carried into the system rather than remaining a one-page adjustment. |

Record “not evaluated” for settings or components not checked. Passing these procedures establishes only the stated application scope, not a general font certification.
