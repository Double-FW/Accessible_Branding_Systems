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
