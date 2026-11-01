---
title: "Text alternatives: purpose and decision process"
guide_id: "ABS-ALD"
version: "0.2.0"
date: "2026-11-01"
source_ids: ["S01", "S06", "S09", "S11", "G01"]
method_status: "Source-constrained editorial synthesis; proposed procedures, not completed research"
related_resource_policy: "Use only the approved connections in RELATED_DOUBLE_FW_RESOURCES.md"
---

# Text alternatives: purpose and decision process

A text alternative is a primary route to image meaning for many customers. Its job is to preserve the information, function and relevant emotional contribution of an image in its actual use. It should sound like part of the same brand communication.

## Decide in context

1. **Write the purpose.** What does this image help the person recognise, understand, feel or do here?
2. **Inspect the combination.** Read the heading, body, caption, control label and image together. Identify meaning that would be lost without the visual element.
3. **Identify function first.** If the image operates as a control, communicate its action or destination through the control's accessible name.
4. **Identify information and emotion.** Include what matters to the message, including a meaningful emotional situation. Do not invent feelings, relationships or facts.
5. **Identify genuinely decorative use.** If removing the image loses no information, function or relevant emotional meaning, it can be excluded from the nonvisual presentation.
6. **Choose the delivery.** Use a concise alternative for straightforward content. For complex content, combine concise identification with visible explanation, structured detail or an equivalent interaction.
7. **Review the rendered result.** Check what assistive technology actually receives and whether nearby content is repeated or missing.

Classification is a property of the image's use. The same asset may be meaningful on a campaign page, functional in a link and decorative beside complete equivalent text elsewhere.

## Choose the right treatment

| Use | Treatment | Example |
| --- | --- | --- |
| Pure visual styling | Explicit empty alternative for an ordinary decorative image; no accessible name contributed by it | A border flourish beside a heading |
| Meaningful information | Concise contextual description | A product feature not explained by the surrounding copy |
| Meaningful emotional situation | Describe the supported situation and relevant observable cues | People smiling together as they unpack in a new home |
| Functional image | Name the action or destination | “Play introduction” rather than “triangle” |
| Image beside an equivalent control label | Let the visible label name the control; suppress redundant icon description | An icon alongside “Search” |
| Complex graphic | Identification, key finding and a route to detailed information or exploration | Chart summary plus structured values |

## Empty is different from missing

In HTML, a decorative image commonly uses `alt=""`. A missing `alt` attribute is not the same treatment and may expose a filename or an unhelpful fallback. In a publishing interface, use the control that produces the intended empty alternative. Do not assume that typing two literal quotation marks into an editor field creates the correct markup. Verify the published output.

Do not hide an actionable image without ensuring its parent control still has an appropriate name. Do not put interactive or essential information in a background simply because that makes decorative handling easier.

**Inherited references:** The supplied graphics guidance includes WCAG 1.1 Text Alternatives, SC 1.1.1 Non-text Content, Level A, and SC 3.2.4 Consistent Identification, Level AA. The first is a guideline-level reference in the supplied wording, not a separate success criterion.

## Method: record the meaning before writing the alternative

Write a short purpose statement for each use: “This image shows the selected product”, “This scene makes the message celebratory” or “This control opens delivery choices”. If the author cannot explain why the image is here, do not default immediately to either a long description or a decorative label. Clarify the editorial decision.

Remove the image temporarily and examine the communication. What information, orientation, function or emotional contribution is lost? Then compare the surrounding content. Some meaning may already be supplied, but a nearby product name does not necessarily convey a scene's emotional narrative. Equally, a repeated decorative flourish should not create a stream of redundant speech.

Classify the actual use and record the rationale where it is non-obvious. This record supports future reuse and helps resolve disagreement between designers, content owners and publishers. It should be brief enough for routine work and more detailed where the choice has consequences.

## Method: choose the accessible content architecture

Decide where each part of the meaning belongs. A short alternative can identify a straightforward image; a control needs a useful name; a complex graphic may need an overview and structured detail; an extended visual story may benefit from visible descriptive content that serves more than screen-reader users.

Do not require one alternative field to carry an entire infographic or compensate for unclear body copy. Make essential proposition, terms and next steps available as ordinary content where possible. Keep visual and nonvisual routes aligned so one does not receive a materially different offer.

Consider how people encounter the content. Some will navigate headings, images or links directly rather than read the page from the top. Give a meaningful image or control sufficient context to make sense in that use without repeating the entire page. Evaluate the resulting sequence and information burden.

## Method: distinguish empty, absent and redundant treatments

The intended implementation for an ordinary decorative image is an explicit empty alternative, not missing authoring work. A publishing system may expose a checkbox, a dedicated decorative option or a field convention. Test what it produces in the actual output. Literal quotation marks, a space or a filename are not interchangeable with the intended empty treatment.

For graphics inside controls, evaluate the complete accessible name. If visible text supplies a complete name, the graphic may be redundant. If it indicates a meaningful state not expressed elsewhere, suppressing it can remove necessary information. The decision depends on the function and relationships, not the appearance of the file in the asset library.

Do not put essential content in an implementation that can disappear under user settings. Describing a background image in a separate field does not automatically ensure the description reaches people. Review the rendered structure and actual access route.

## Outcomes and operational controls

The intended outcome is a proportionate nonvisual experience that preserves meaningful content and action without avoidable repetition. Quality depends on content and implementation together. The content owner decides meaning; the publisher verifies delivery; the reviewer examines whether the complete experience works.

Build the decision into commissioning and publishing. Allow a documented decorative choice rather than forcing meaningless text into every field. Require contextual review for meaningful images and re-review after reuse, crop, translation or changed surrounding copy. Do not claim that a universal mandatory-field rule establishes accessibility.

## Tests

| ID | Method and procedure | Expected result |
| --- | --- | --- |
| ALD-01 | Editorial review: compare the purpose statement, image, surrounding text and proposed treatment. | The classification accounts for function, information and relevant emotional meaning. |
| ALD-02 | Manual/technical: publish a decorative image and inspect its actual markup and assistive-technology presentation. | The intended empty treatment is delivered without stray quotes, filenames or redundant output. |
| ALD-03 | Assistive-technology/task: inspect image-containing controls and use them in context. | Their names communicate the action or destination, with meaningful states retained and duplication avoided. |
| ALD-04 | Editorial/task: inspect complex content and follow the route from concise identification to detail. | Necessary information and choices are actually available; the route is usable and not merely promised. |
| ALD-05 | Process review: reuse an asset with a different purpose and inspect the review workflow. | The new context triggers an appropriate decision instead of inheriting an unquestioned permanent alternative. |

A structural check can identify missing attributes or fields. It cannot decide whether an emotional contribution is important or whether a description preserves the intended meaning.
