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
