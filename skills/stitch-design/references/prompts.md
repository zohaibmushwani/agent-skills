# Prompts

Replace <...>. One paragraph each when typing into Stitch.

## A. First prompt
Design a high-fidelity <platform> app (<size>, <theme>) called <name>: <what it does>, for <audience>. Art direction '<name>': <adjectives for the mood>; signature <one memorable surface or element>; signature art drawn as <vector or photo, how many layers, each object, solid hex fill per layer, height in dp, each layer clearly lighter or darker than its background, kept clear of text>; repeat the signature on the result screen; one dominant element per screen. Design system: <font>, primary <hex>, text <hex>, secondary text <hex>, background <hex>, accent <hex>; type scale <sizes>; radius <cards n, chips n, inputs n, buttons n>, one corner family with no square controls; spacing <grid>. Rich and realistic from the start: imagery that fits <category> (photos only if the product is visual, otherwise vector illustration or icons), soft gradients, layered shadows, realistic sample content; never wireframe-like or empty. Accessibility: text at least 12sp, targets at least 48dp, strong contrast; filled mid or dark brand-colour buttons take white label text (if white is under 4.5:1, darken the fill, for example #047857), dark text only on clearly light fills (mint, pastel). Ads: <rules>. Create now only these 3 screens: <hub, core task, result: elements in order, real sample content, state, what fills the lower part, with its height and its gap to the element above>. Empty, future or inactive items: <exact look, for example no fill, 1.5dp outline hex>.

## B. Next batch (4 to 6 related screens)
<one line on what was good>. Same design system and rich realistic style. Create these new screens: 1) <screen>: <elements in order, sample content, state>. 2) ... Ads: <where none>. Text never below 12sp, targets at least 48dp. Nothing clipped, no large empty areas.

## C. Money card or conversion dialog (one at a time)
Change only <element> on <screen>; keep everything else. Problem now: <fault>. Redesign as <size, radius, gradient hexes>. Content from top: <badge>; headline <size> '<benefit-led copy>'; three short benefits with filled check circles; <inline SVG vector art, size, position, never over text>; <savings pill if true>; full-width 48dp button <colour> '<action>'; under it '<real price, period>. Cancel anytime.' Strong contrast. No timers or fake urgency.

## D. Fix round
<what improved>. Refine only <element/screen>, keep <list>. 1) <fault seen> -> <exact change with size/colour/copy>. 2) ... Change nothing else.

## D2. Accessibility fix (one screen)
Small accessibility fix on this screen only, keep everything else exactly as is and keep the frame exactly <390x884>. 1) <element>: must be at least <48px> by <48px> (visual size stays <24px>). 2) <text>: <12px> or larger. Pure static markup, no JavaScript, nothing hidden at load, everything visible inside <884px>. Verified to work in one round when sent to a single selected screen; give exact numbers, not 'larger'.

## E. Redesign beside the old set
Act as a world-class product designer. Self-critique of the current screens: <faults you saw>. Create <n> NEW screens named '<Screen> V2'; keep the existing screens unchanged. New art direction '<name>': <signature, colours with their one job each, type contrast, what to remove>. <SCREEN V2>: <dominant element, then the rest in order>. ... No text inside illustrations, no invented user facts, nothing clipped, no large empty areas.

## F. Locked preamble (put before every batch)
Follow the anchor screen '<name>'. Keep unchanged: bottom navigation <items in order, icons, labels>; header <position, back button, title style>; colours <name (#hex) for role>; fonts; radius; icon set; component styles.

## G. Standardize pass (select the drifted screens first)
Make the header and bottom navigation of the selected screens match '<anchor>' exactly: <items, icons, sizes>. Change nothing else.

## Prompt shape
One line of purpose and mood, then the design system (each colour as name, #hex, role), then numbered sections from top to bottom. For an edit: location, style, size, then "change only this". Do not mix a layout change and new components in one edit. Keep a prompt well under 5,000 characters.

## Skeletons that worked
Shapes only. Fill every <...> from the current project; never reuse content from another one.

**Enrich a plain set.** The designs look too plain and wireframe-like. Redesign ALL <n> screens (<names>) to be realistic, asset-rich, modern and still clean, like a top app in <category>. <screen 1>: <what imagery goes where>. <screen 2>: <...>. Use <gradient direction>, layered soft shadows, varied card treatments. Keep the same design system, 4.5:1 contrast, 48dp targets, text 12sp or larger, the same ad rules and all current content.

**Fill empty areas.** Fix <n> screens, keep their structure. 1) <screen>: the <region> is empty and flat. Add <named content with sample values>. 2) <screen>: <element> is cut off. Wrap into <n> full rows and leave nothing clipped.

**Replace weak raster art.** <element> only: delete that raster image completely. Draw the artwork as inline SVG vector instead, not a generated picture: <shape>, <width>dp, gradient <hex> to <hex>, placed <position>, never overlapping text. No blend modes, no opacity on it. Change nothing else.

**Dialog set.** Create <n> dialogs, each a centred card with radius <n> over a dimmed app screen, inline SVG icons, no raster art, no ads: 1) <name>: title '<copy>', text '<copy>', primary button '<copy>', secondary '<copy>'. 2) ...
