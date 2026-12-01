---
name: app-design-studio
description: Design consistent, usable screens and states for mobile apps, websites, and web apps. Use for UI concepts, screen inventories, visual design, or design handoff; respect whether the user wants planning, images, or implementation.
---

# App Design Studio

Create clear, believable interfaces that support the user's real task. Follow the requested scope: an inventory is not permission to generate images, and a request for UI concepts is not a request to implement an app. Use the user's language in conversation.

## 1. Understand the work

- Identify the users, primary job, platform, requested deliverables, and existing examples or constraints. Inspect supplied source data when it matters. Ask only about decisions that cannot reasonably be inferred.
- List only screens and states needed for the requested workflow. Do not automatically add onboarding, authentication, dashboards, or other generic screens. Preserve an existing design system when available.
- For a web app, design for desktop and a narrow viewport as needed; for a mobile app, use the requested device conventions. Do not label a website as a mobile app or add device frames unless requested.

## 2. Choose one direction and keep it consistent

- Start with one representative, high-value screen in one direction. If the user has already chosen a style or provided a reference, use it. Generate alternatives only when requested or when a single direction cannot resolve a material uncertainty.
- Before generating siblings, record a short design contract: navigation and its labels, layout, typography, background and surface colors, one restrained accent, key components, spacing, and responsive behavior. Use this same contract and the approved reference image, when supported, for every subsequent screen. Do not independently reinvent navigation, icons, colors, or workflow steps.
- Keep working interfaces calm and easy to scan. Prioritize the primary task, plain labels, realistic density, and visible next actions. Use color for hierarchy and state; avoid large saturated areas, excessive decoration, oversized hero banners, nested cards, and invented dashboards unless the brief calls for them. Distinctive design should serve the product, not compete with it.
- One representative image is usually enough to establish the style. Do not automatically generate three directions, a component board, every state, or multiple responsive variants. Generate the deliverables the user actually requested. A request for all screens authorizes those screens; use a deliberate sequence and reuse the reference rather than making independent parallel style explorations.

## 3. Write short, specific prompts

Describe the screen's purpose, intended users, primary action, essential content, layout, target viewport, and the shared visual contract. Include exact critical text and data only where needed. For example:

> Design the bill review page for a transport operator. Show the selected vehicle, matched trips, fuel entries, and a clear Continue action. Use the approved navigation, typography, neutral surfaces, and restrained accent. Desktop web layout; preserve the supplied values.

Keep prompts concise; add detail only when it changes the result. Use real user-supplied names, brands, and data when authorized; label invented examples and never present them as actual records. Do not invent amounts, statuses, or connected integrations. For dense tables or financial data, keep a verified text specification as the source of truth: image generation can misspell text and fabricate or alter numbers.

When editing, identify the reference, request the smallest necessary change, and say what to preserve. Review each output before using it as a reference. If an image is wrong, prefer one targeted edit; do not repeatedly regenerate minor imperfections. If the result still cannot represent exact data, disclose the limitation and provide the correct text alongside the concept.

## 4. Review and hand off

- Check the requested screens against the inventory and user-provided examples. Check navigation, repeated components, step order, labels, data, readability and a clear primary action. Check representative narrow layouts when responsive behavior is in scope.
- Aim for accessible contrast and appropriately sized text and controls. Do not claim measured accessibility, precise element sizes, real functionality, or successful integration from a generated image alone. Report what was actually checked and any remaining inconsistencies.
- Save requested images and a concise design contract / handoff in the user's project when a repository is requested or multiple screens require it. Keep example data and verified calculations separate from visual mockups. Clearly label visual concepts as concepts.
- If the user requests implementation as well, follow the project's existing code and design conventions, reuse components, and verify the running interface in appropriate viewports. Do not write implementation code when the user asks for design only.

## Optional resources

Consult `references/web-design.md` for web layout and responsive considerations, `references/interaction-and-density.md` for interaction clarity, and `references/image-qa-loop.md` for image review when useful. For reviewing generated images use `references/qa-rubric.md` (mismatch checks, usability, aesthetics, realism, verdict); when the user wants several design options, use `references/directions.md` (options must differ by screen arrangement, not just colour); for components, colour roles, a component board, design-to-code or fidelity checks use `references/design-system-handoff.md`; when a defect is tagged, add the matching repair line from `references/rule-templates.md` to the next prompt. These are reference material, not a mandatory sequence or generation quota; this file and the user's instructions take precedence. Existing scripts can help when their inputs and measurements exist; do not fabricate specs to make checks pass.
