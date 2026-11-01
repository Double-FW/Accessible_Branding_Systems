---
title: "Research and measurement"
guide_id: "ABS-EVM"
version: "0.2.0"
date: "2026-11-01"
source_ids: ["S01", "S02", "S05"]
method_status: "Source-constrained editorial synthesis; proposed procedures, not completed research"
related_resource_policy: "Use only the approved connections in RELATED_DOUBLE_FW_RESOURCES.md"
---

# Research and measurement

Begin with a decision: what does the team need to learn to choose or improve a treatment? Define the population, task, context, version, comparison and intended outcome before choosing a metric.

## Evaluate the whole causal chain

| Evidence dimension | Example question | Example evidence |
| --- | --- | --- |
| Recognition | Do people identify the organisation and relevant product? | Identification and confusion patterns in realistic context |
| Meaning | What proposition, mood or expectation do they take away? | Interpretation interviews and comparative presentation studies |
| Functional use | Can they understand, act, verify and recover? | Meaningful task observation, errors and assistance required |
| Effort | How much time, navigation, attention and repetition are needed? | Task measures interpreted with observation |
| Emotional experience | Do customers feel capable, confident, respected and safe? | Appropriate rating questions and qualitative explanation |
| Technical behaviour | Does the implementation survive supported settings and technologies? | Reproducible technical and assistive-technology checks |
| Continued experience | Is trust or satisfaction sustained over repeated use and change? | Follow-up studies, feedback and retention interpreted in context |

Do not equate retention with satisfaction: switching costs or lack of choice can keep an unhappy customer. Do not use conversion as proof that the customer understood the commitment.

## Compare routes to the same outcome

Evaluate visual and nonvisual routes explicitly, then examine relevant low-vision, hearing, cognitive, motor, language and contextual needs. Do not treat a nonvisual perspective as a complete proxy for everyone with a vision impairment.

For image equivalence, compare access to facts, intended narrative, dignity and emotional interpretation. Do not require identical emotional scores or assume different reactions prove a description failed. Investigate the cause and retain uncertainty.

Use synthetic personas and simulations to organise questions and possible barriers. Label them clearly. They cannot establish lived experience, satisfaction or actual compatibility.

## Research through delivery

Involve disabled people when framing requirements and testing concepts. Use expert review and technical checks to resolve known issues as work develops. Before final evaluative research, remove preventable defects that would obscure the questions participants are being asked to help answer.

Match the method and sample to the decision. A small formative study can reveal a serious barrier; it cannot estimate prevalence for an entire audience. A large preference sample does not erase an exclusion reported by a smaller group. Do not invent universal minimum samples or use statistical significance as the only decision rule.

Record observations separately from interpretations. Findings should identify their scope, conflicting evidence, missing perspectives and next step. Use “insufficient evidence” or “not evaluated” when appropriate, rather than silently treating missing data as success.

## Method: define an evaluation agreement before choosing tests

Write the decision, customer goal, brand meaning, material risks and proposed scope. Identify the questions that can be answered through content or technical inspection and those requiring observation, interpretation or experience evidence. Agree what would count as a supported decision and what would require rework or more evidence.

Acceptance conditions should be specific to the task. “Customers can identify the selected option and explain its consequence” is more actionable than “the design is accessible”. Define relevant accuracy, effort or time expectations with a rationale where the project needs them. Do not invent universal thresholds for trust, comfort, comprehension or emotional equivalence.

Keep the standards context in the existing topic references separate from these inclusive outcome conditions. Neither a technical criterion nor a preference study establishes every outcome. The evaluation plan should show how different evidence contributes to the decision.

## Method: build a coverage model

Select tasks, content, states, languages, technologies and access approaches according to the intended use and consequences of failure. Include meaningful combinations where they affect the task. A separate test of large text and a separate test of narrow layout may not expose the combination's clipped action area.

Record missing coverage explicitly. “Not evaluated” means unknown, not a pass. “Not applicable” requires a reason tied to the task and implementation. Avoid claiming complete coverage because every guide has at least one checked item; relevance depends on the actual product and customer journey.

Recruit and facilitate ethically. Explain the activity accessibly, provide appropriate participation arrangements and distinguish customer evidence from expert review. Include disabled people in framing and early exploration as well as evaluation. Remove known preventable defects before final research so participants can address the unresolved experience questions rather than rediscover an obvious technical failure.

## Test classification and result recording

Every test in these guides is a proposed specification. No result is implied by its inclusion. The ID identifies a local guidance test, not a standards clause. Retain the ID and revision when using it in a project and adapt the procedure transparently to the actual scope.

| Method class | Useful for | Limit |
| --- | --- | --- |
| Automated or assisted technical check | Selected structural conditions, measurements, consistency and regressions | Cannot establish meaningful alternatives, cultural fit, dignity or satisfaction. |
| Manual/rendered or assistive-technology task | Actual presentation, operation, relationships and state behaviour | A reviewer's result does not represent every person's strategy or experience. |
| Expert content/design review | Meaning, implementation rationale, likely barriers and source consistency | Identifies reasoned concerns; it does not replace customer evidence. |
| Participant research | Observed use, interpretation, effort and reported experience | Findings are bounded by participants, tasks, context and method. |
| Process/data-governance review | Ownership, workflow integration, provenance and privacy controls | A documented process does not prove the delivered experience is good. |

For implementation checks, record met, not met, not evaluated or not applicable with rationale. For research questions, record supported, partly supported, not supported, conflicting or insufficient evidence, with a bounded explanation. Do not turn an interview response into a binary technical pass.

Each execution should record the test ID and guide revision, application/content version, preconditions, task, environment, method, expected outcome, observation, evidence reference, result, limitation and owner. Distinguish pre-existing findings from results of this execution. If a procedure was modified, record why and what the change prevents the result from establishing.

## Method: analyse comparable outcomes without flattening difference

Compare the opportunity to understand, act, verify, recover and experience the intended narrative. Include time, effort and assistance where relevant, but interpret them in context. A person who eventually completes only after finding an undocumented workaround has not necessarily received an equivalent experience.

Preserve unsuccessful tasks, negative cases and conflicting interpretations. Disaggregate by relevant task and access context where privacy and sample strength permit. Do not publish small-group conclusions that expose individuals or imply population prevalence from a few observations.

If evaluating a proposed improvement, record other changes to copy, audience, placement or channel. A simple before/after result can be informative, but it does not establish that accessibility alone caused a commercial change. Avoid deliberately maintaining a known material barrier as a control condition. Compare suitable accessible treatments or a defensible prior baseline and state the limits.

## Method: close the loop after a finding

Turn each material finding into a design or process action with an owner. Identify the underlying rule, asset or template so the fix can improve future delivery. Retest the affected outcome and inspect dependencies when the change is shared. Keep the original failure and the revised result connected rather than deleting the history after a fix.

Report technical, functional and experiential findings separately, then explain their relationship. State remaining limits and the scope for which the decision is supported. Do not claim complete accessibility, universal emotional equivalence or legal conformity from this repository's test set.

## Evaluation-governance tests

| ID | Method and procedure | Expected result |
| --- | --- | --- |
| EVM-01 | Review the decision, claim and methods before execution. | Each claim has relevant evidence planned; inappropriate proxy measures are identified. |
| EVM-02 | Inspect coverage across tasks, states, access approaches, languages and meaningful combinations. | Important unknowns are visible and prioritised rather than counted as passes. |
| EVM-03 | Reconstruct a sampled result from its execution record and evidence reference. | The procedure, observation, judgement and limitations can be distinguished and repeated where appropriate. |
| EVM-04 | Compare summary results with negative and contradictory evidence. | An average cannot conceal a material barrier, coercive choice or excessive effort. |
| EVM-05 | Trace a finding through a correction, dependency review and retest. | The action improves the relevant outcome and informs the reusable system where applicable. |
| EVM-06 | Review the final claim against tested scope and evidence states. | Untested behaviour remains unknown and claims do not exceed the evidence. |
