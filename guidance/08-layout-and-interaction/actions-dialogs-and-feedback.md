---
title: "Actions, dialogs and feedback"
guide_id: "ABS-ACT"
version: "0.2.0"
date: "2026-11-01"
source_ids: ["S01", "G02", "G04"]
method_status: "Source-constrained editorial synthesis; proposed procedures, not completed research"
related_resource_policy: "Use only the approved connections in RELATED_DOUBLE_FW_RESOURCES.md"
---

# Actions, dialogs and feedback

A call to action must communicate a meaningful choice and behave consistently with its purpose. Use a link for navigation and a button for an action. Choose appearance and labels that help people predict the result rather than requiring them to guess how a branded shape works.

## Action patterns

Specify default, hover, focus, active, selected, loading, success, error and inactive states where applicable. Preserve an identifiable target and visible focus under user colour settings. Include the icon and label within the active area where appropriate.

The supplied action guide describes a 24 by 24 CSS pixel target and recommends larger targets, including 44 by 44, where practical. Treat these as inherited design guidance. Do not turn its simplified spacing discussion into a complete standards exception rule. Evaluate adjacent targets and the real interaction, especially where selecting the wrong action has consequences.

**Inherited reference:** The action guide cites WCAG 2.2 SC 2.5.8 but gives it a contrast-related title despite discussing target size. Retain the identifier as an inherited reference and keep the title discrepancy visible in the reference register.

## Modal dialogs

Use a modal when the interruption is necessary to the immediate task. Avoid automatically opening promotional dialogs that displace reading or hide the desired content.

Document how focus enters, moves within and leaves the modal. While modal, interaction with underlying content should be prevented consistently. Provide an understandable keyboard route to close or complete it, and return focus to the trigger or another logical continuation when the trigger is no longer available. Explain the action and any consequences before commitment.

## Notifications and recovery

Provide feedback where it supports the current task, with appropriate delivery to assistive technology. Choose interruption level according to urgency. Repeated announcements and competing alerts can obscure the outcome rather than clarify it.

Do not put essential instructions only in a brief toast or a distant corner. Keep meaningful feedback available and retrievable, including a clear explanation of what happened and what the customer can do next. Preserve dignity: describe the problem and route forward without blaming the customer for a design-induced error.

**Inherited references for dialogs and notifications:** WCAG 2.1 SC 2.1.1 Keyboard, Level A; SC 4.1.3 Status Messages, Level AA; SC 3.2.2 On Input, Level A. No further criteria are added here.

## Method: define the action contract before styling

For every recurring call to action, write what happens, what the person needs to know first, how success is confirmed and how they can recover. Distinguish moving to information from committing to a transaction or changing a setting. Choose the underlying control and naming to match that behaviour.

Document the complete state model. A label may change while a request is processing, a control may become temporarily unavailable and a result may fail. Define how each state is communicated visually and through relevant assistive-technology routes. Avoid a branded spinner or colour change as the only evidence that anything happened.

Keep the wording proportionate to the consequence. An expressive invitation may be appropriate for exploratory content; a consequential commitment needs a clear description. Do not use ambiguity to encourage activation. Include relevant conditions before the action rather than explaining them only after commitment.

## Method: make interruption a deliberate design decision

Before choosing a modal, ask why the information must interrupt the current activity and whether an inline or otherwise persistent treatment would serve better. A marketing objective alone does not establish that customers should lose their current reading position or interaction context.

If a modal is appropriate, specify the trigger, initial focus, internal sequence, available actions, dismissal route and continuation. Check keyboard behaviour and the relationship with underlying content in the actual implementation. Include long content, validation errors and narrow/magnified layouts; a short successful example may hide a broken completion route.

Use notifications for suitable information and define how long the information remains available. Essential feedback must be retrievable when a brief notification is missed. Choose announcement behaviour according to urgency and task relevance, not simply the visibility of the visual design. Prevent repeated status changes from overwhelming other output.

## Method: review agency and recovery

Walk through mistakes a customer could reasonably make: activating twice, choosing the wrong option, submitting incomplete content, losing a connection or dismissing a dialog. Define what information and work are preserved and how the person learns the result.

Explain the error without blaming the customer and place recovery near the relevant task. Where correction is impossible, explain what happened and the available next step. Do not repeatedly show the same failed prompt without new information or a usable support route.

Review the balance between action and refusal. The brand can be expressive without obscuring decline, close, back or cancel. Compare the effort required to accept and to refuse a proposition; investigate coercive differences rather than considering conversion alone.

## Outcomes and operating integration

The intended outcomes are predictable action, informed choice, discoverable feedback and recoverable mistakes. Maintain action patterns in the design and content system so campaign teams inherit appropriate labels, states and keyboard behaviour. Record material variations and test their actual application.

The inherited target-size advice above is a starting point for design, not a complete exception algorithm. Inspect hit areas, spacing and actual neighbouring actions in representative devices and conditions. A dimension in a design file does not prove that the published target has that size.

## Tests

| ID | Method and procedure | Expected result |
| --- | --- | --- |
| ACT-01 | Manual/technical: compare the stated purpose, control type, name and resulting operation. | Appearance, accessible information and behaviour communicate a consistent action. |
| ACT-02 | Keyboard/task: open, traverse, complete and dismiss a modal, including error and long-content states. | Context and focus are managed coherently; the person can complete or leave and continue. |
| ACT-03 | Rendered/assistive-technology: trigger loading, success and failure and inspect feedback and announcements. | Result and recovery are available without unhelpful repetition or dependence on a transient visual cue. |
| ACT-04 | Manual: inspect actual targets and nearby alternatives under supported input conditions. | Controls can be identified and activated without avoidable accidental selection. |
| ACT-05 | Agency review/research: compare acceptance, refusal and recovery routes and ask people to predict consequences. | Choices are informed and usable; pressure or ambiguity is recorded rather than rewarded as engagement. |
