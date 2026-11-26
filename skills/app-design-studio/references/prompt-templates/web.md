# Web UI prompt patterns

Adapt these short patterns to the user's product and the shared design contract. They are starting points, not fixed layouts, word counts or requirements to generate extra screens.

## First representative screen

> Design [screen] for [user] to [primary task]. Show [essential content] and [primary action]. Use [visual direction], with readable typography and a restrained palette. [Desktop / narrow] web layout, without browser chrome or device frame.

## Related screen

> Design [screen] so the user can [task]. Show [essential content and action]. Match the reference's navigation, type, colors and components. Preserve [critical labels or verified values]. [Viewport] web layout.

Pass the accepted screen as the style reference where supported. Reuse the same navigation and progress steps; don't invent a different shell per image. Only request exact strings, rows or counts that are needed to understand the screen. Label fictional data clearly; do not invent financial amounts or connection states.

## Targeted edit

> In the reference, change [one specific issue]. Preserve the layout, navigation, type, colors and all other content.

Inspect the result. For exact text and arithmetic, maintain a verified written specification; generated images alone are not reliable evidence. Only make additional images or responsive variants when they support the requested deliverable.
