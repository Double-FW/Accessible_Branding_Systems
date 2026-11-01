---
title: "Typography: languages and writing systems"
guide_id: "ABS-LNG"
version: "0.2.0"
date: "2026-11-01"
source_ids: ["S03", "S04"]
method_status: "Source-constrained editorial synthesis; proposed procedures, not completed research"
related_resource_policy: "Use only the approved connections in RELATED_DOUBLE_FW_RESOURCES.md"
---

# Typography: languages and writing systems

Language support is a brand commitment. Missing characters, broken shaping or an inappropriate replacement font can interrupt reading and communicate that a person's name or language was not anticipated.

## Specify actual requirements

List the languages, scripts, territories and content types the service needs. Include names, diacritics, punctuation, currency and other symbols, and mixed-language content. Do this before commissioning or selecting a type family.

Use the supplied writing-systems article to prompt questions about different letterform structures, joining, marks and reading directions. Its broad historical and script-classification statements are not needed to specify a brand system and should not become rules or reader comparisons.

## Test more than character presence

A font can contain the necessary glyphs while the rendered text still fails. Check shaping, joining, marks, combinations, line breaks and mixed-direction material in the intended applications. A joining script rendered as separated characters cannot be repaired by giving it more space.

Evaluate spacing by script. Latin tracking, capitalisation and headline conventions do not automatically transfer to another writing system. Allow script-specific settings and, where necessary, companion families that preserve the intended tone without forcing one visual model onto every language.

## Develop with fluent readers

Use realistic translated content and native names rather than decorative pseudo-text. Include people who read the relevant script in design and evaluation. Ask about comprehension, comfort and cultural appropriateness as well as visual similarity to the primary identity.

Maintain language and script coverage in the asset specification. Test updates and fallback states with the same sample corpus. When support is incomplete, record the gap and its effect on the relevant customers; do not silently substitute a broken or unreadable treatment.

## Method: build a language and script requirement map

Start with the languages and scripts customers actually use in the service, including names entered into otherwise single-language interfaces. Identify the reading direction, shaping needs, marks, punctuation, numeric formats and mixed-language content relevant to each application. A language requirement is not satisfied by a font menu claiming broad coverage.

For each requirement, record the responsible language reviewer, font treatment, fallback route, sample strings, publishing environment and outstanding questions. Include product naming, search, account details, error messages and downloadable outputs. A name may render correctly in a form yet fail in a confirmation image or exported document.

Do not infer script behaviour from a broad historical classification. Use the supplied material to recognise the need for script-sensitive work, then rely on the actual language requirement and competent review. If that expertise is absent, identify the gap and avoid making authoritative claims about unfamiliar orthography.

## Method: create meaningful samples and review them in use

Ask fluent readers to supply or validate representative strings. Include normal passages and challenging combinations, not only a few display words. Use real linguistic content or clearly fictional names appropriate to the language; avoid decorative strings that resemble writing but have no meaning.

Inspect joining, marks, combinations and line breaks at intended sizes and weights. Check whether marks collide or are clipped, whether the word remains recognisable when wrapped and whether punctuation stays with the relevant content. Review mixed-direction names, identifiers and surrounding labels in the actual application, not only in a font specimen tool.

Use script-appropriate setting. The primary brand family's exact visual proportions may be unsuitable for another script. Define the emotional qualities and hierarchy to preserve, then allow the typography needed to express them fluently. Cultural coherence is more useful than forcing identical letter shapes or spacing.

## Method: plan localisation as a design dependency

Reserve time for translation, language review and rendered review in the initial brief. Test text expansion and alternative line breaks before finalising layouts. Keep product meaning, conditions and calls to action consistent while allowing idiomatic wording.

Localise text alternatives, captions, labels and error messages together with visible campaign copy. A translated page with descriptions left in another language is an incomplete experience. Review whether a cultural reference or image narrative still carries the intended meaning; literal translation alone may not answer that question.

## Outcomes and records

Customers should be able to read their language and names correctly, understand the proposition and encounter a culturally appropriate expression of the brand. Record script support and known limitations at asset and template level. A successful test in one browser, script or language must not be generalised to untested combinations.

If a required script cannot be supported by the preferred type asset, propose a suitable companion treatment and evaluate it. Do not silently remove the language from the project or present broken rendering as an unavoidable brand constraint.

## Tests

| ID | Method and procedure | Expected outcome or evidence |
| --- | --- | --- |
| LNG-01 | Process review: compare required languages, customer-entered names and channels against the coverage map. | Every requirement has a defined treatment, reviewer and status; omissions remain explicit. |
| LNG-02 | Expert/rendered: inspect validated strings for joining, marks, combinations and line breaks in supported environments. | Correct, readable language rendering within the tested scope; errors are reproducible. |
| LNG-03 | Manual/task: enter representative names and follow them through confirmation, search and output. | The same meaningful text survives the relevant journey without missing characters or corruption. |
| LNG-04 | Language review: inspect visible copy, descriptions, captions and controls in context. | Equivalent proposition and appropriate language across content routes; untranslated elements are identified. |
| LNG-05 | Participant research: ask fluent readers to interpret the treatment and explain emotional or cultural associations. | Evidence of comprehension and cultural fit, with disagreement and sample limits preserved. |

Automation can flag missing fields or some rendering defects. It cannot establish idiomatic quality, cultural meaning or competent script treatment on its own.
