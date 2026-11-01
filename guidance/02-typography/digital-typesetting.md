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
