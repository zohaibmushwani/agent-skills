# Web design guidance

Apply the main `SKILL.md` workflow. Select layouts and views for the user's actual site or web app; do not generate a fixed set by default.

- A marketing site may need narrative and imagery. A work tool needs clear actions, readable data, filters, feedback and efficient scanning. Do not force a promotional hero into a routine workflow.
- For web apps, 1440x900 desktop and 390px narrow are useful reference viewports. Use the viewports relevant to the request; a responsive requirement does not automatically require two generated images for every screen.
- Keep the same navigation, typography, colors, action labels and component behavior across related pages. Reuse a chosen visual reference when available. At narrow widths, keep primary actions and essential data visible; adapt dense tables into readable rows or another suitable pattern.
- Use plain labels, sensible spacing and accessible controls. As practical targets, body text around 16px, table text at least 14px, touch targets around 44px, text contrast 4.5:1 and no horizontal page scrolling at narrow widths. Treat these as design goals, not measurements of an unmeasured image.
- Use loading, empty, error or sync-failed states when relevant to the product. Include them in the deliverable only as requested or needed to convey the workflow.
- Review the visible image for hierarchy, content, consistency and legibility. Verify exact numbers and labels against the source independently. Do not claim real browser behavior or accessibility checks from static image concepts.

For short prompts see `prompt-templates/web.md`.
