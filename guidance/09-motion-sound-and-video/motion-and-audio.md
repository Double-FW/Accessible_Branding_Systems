---
title: "Motion and audio identity"
guide_id: "ABS-MOT"
version: "0.2.0"
date: "2026-11-01"
source_ids: ["S01", "G08"]
method_status: "Source-constrained editorial synthesis; proposed procedures, not completed research"
related_resource_policy: "Use only the approved connections in RELATED_DOUBLE_FW_RESOURCES.md"
---

# Motion and audio identity

## Motion with purpose and control

Define what motion communicates: feedback, a relationship, progress or expression. Provide a reduced-motion or static presentation that preserves the message and action. Honour supported user preferences rather than requiring people to discover a separate setting after encountering an effect.

Avoid unnecessary full-screen panning, parallax, repeated peripheral motion and surprising context changes. The supplied source suggests 500 milliseconds and 25% of the screen as design heuristics. They are not safety guarantees or universal thresholds; an effect below either value may still cause difficulty.

Make ongoing motion controllable. The supplied guidance calls for pause or stop controls for animations running beyond five seconds and discourages unexpected autoplay, especially with sound. Ensure controls work through supported input methods and remain available in reduced-motion presentations.

Avoid flashing or strobe effects and assess potentially harmful material before release. A warning does not make an unsafe effect safe or prove that customers can avoid exposure.

**Inherited motion references:** WCAG 2.1 SC 2.3.3 Animation from Interactions, Level AAA, retained as an existing enhanced reference; SC 2.2.2 Pause, Stop, Hide, Level A. The source also invokes the principle of understandability. SC 1.1.1 Non-text Content, Level A, already appears for meaning-bearing animation.

## Audio identity

Document the meaning of sonic marks, feedback and spoken voice. Distinguish expressive sound from functional status. Provide another way to obtain essential information and avoid competing with speech or assistive-technology output.

Do not differentiate important sounds by pitch alone. Rhythm and duration may offer additional distinctions, but test their meaning with people with different hearing and sensory needs. The supplied material's specific frequency example must not become a universal audio prescription.

Let people control sound and persistence. Some contexts require silence, and some customers cannot hear the cue. A silent experience should preserve confirmation, orientation and recovery.

**Inherited audio reference:** WCAG 2.1 SC 1.4.2 Audio Control, Level A, retained from the motion/autoplay guidance.

## Method: create a purpose-based motion and sound vocabulary

Inventory each use: identity expression, transition, feedback, progress, attention or narrative. State the information it carries, its trigger, duration or persistence, whether it repeats and the available static or silent expression. Avoid making one dramatic effect the default for unrelated tasks.

Define consistent relationships between effects and meaning. Similar state changes should not behave unpredictably across campaigns and services. Do not assume that novelty creates positive engagement: motion or sound may also consume attention, obscure reading or interrupt another output.

For heritage identities, identify the recognisable form, sequence or rhythm. Explore a reduced-motion or static treatment that retains the key information and character. For sonic identity, consider what is conveyed through rhythm, timing, voice and context rather than pitch alone. These are design hypotheses to evaluate with relevant audiences, not guarantees that one pattern serves everyone.

## Method: design alternatives before production

Storyboard the standard and reduced-motion versions together. Specify what replaces an effect that communicates a relationship or progress. Simply removing a transition may remove information; provide a clear state, label or static sequence where needed. Ensure controls are present and usable in both presentations.

Plan a silent route to meaningful audio and a nonvisual route to meaningful animation. A functional tone needs an equivalent status or message. A narrated or expressive sequence may need a fuller content alternative depending on its purpose. Do not reduce a rich message to “animation” or “sound played”.

Respect supported user settings from the start of the experience. A person should not need to endure a problematic effect before reaching its control. Where product controls exist, make their scope and persistence understandable and keep ordinary system preferences effective.

## Method: assess exposure, distraction and orientation

Review the actual effect in its surrounding task. Consider repetition over a session, peripheral motion, large panning, sudden changes and interaction with reading or assistive-technology output. A brief effect repeated frequently may be more intrusive than its isolated demonstration suggests.

Treat the inherited size and timing suggestions as heuristics only. They do not establish protection from seizures, vestibular effects or other harm. Use competent assessment for potentially hazardous material and do not ask susceptible participants to establish safety through exposure. Remove or revise hazards before ordinary user evaluation.

For magnification, check where content starts and ends after movement and whether the user can locate the continuation. For sound, check speech intelligibility, masking and the practical ability to stop it. Do not make a warning the only solution to an effect that could be removed or made optional.

## Outcomes and deliverables

Produce a vocabulary record with purpose, trigger, variants, control, update behaviour, meaning and test scope. Intended outcomes are useful feedback, preserved identity, manageable stimulation and reliable orientation across relevant presentations. Customer research can assess experience after technical and safety concerns have been addressed; it cannot turn an unassessed hazard into a safe design.

## Tests

| ID | Method and procedure | Expected result |
| --- | --- | --- |
| MOT-01 | Manual/task: enable supported reduced-motion preferences before entering the experience. | Core meaning and operation are available from the beginning without requiring exposure to the full effect. |
| MOT-02 | Manual/input: pause, stop or avoid applicable ongoing content through supported input methods. | Controls are discoverable and effective, including in alternative presentations. |
| MOT-03 | Task/assistive-technology: use the service with audio muted or animation unavailable. | Important progress, results and narrative remain available through the intended alternative route. |
| MOT-04 | Magnification/task: trigger relevant transitions and continue the task. | Content movement does not leave the person without orientation or a discoverable next step. |
| MOT-05 | Production review: inspect potentially harmful effects and their assessment record before participant exposure. | Hazards are removed or appropriately resolved; heuristic values and warnings are not used as proof of safety. |
| MOT-06 | Experience research: evaluate recognition, distraction and control in repeated ordinary use after hazards are addressed. | Findings show how the expression supports or competes with the task; individual differences remain visible. |
