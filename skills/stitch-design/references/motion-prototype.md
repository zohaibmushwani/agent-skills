# Motion and prototype

Per-screen motion (the spec below) goes into each batch prompt. Do the prototype and the developer motion table only after the static screens pass.

## Choose the tool
- **Stitch** (CSS motion, quick demo of one flow): observed to work only partly. Screen toolbar > Interact (or key `i`) runs a screen.
- **Figma** (developer handoff, full app flows): preferred when the designs live in Figma. Read existing flows with the Figma tools first and match their timing.

## Motion spec to state in the prompt
Duration and easing per element: enter 250-400ms, stagger 80ms, press scale 0.97, easing cubic-bezier(0.2,0,0,1). Splash auto-advance about 1.8s with a 0.25s dissolve (as used in the reference file). Honour reduced motion.

## Stitch prompt rules (learned the hard way)
- "All content visible by default; no opacity 0 in base styles; animations only enhance and must end visible." Without this, screens rendered completely white.
- Navigation links: name each control's target screen in the batch prompt that creates it. After each batch read the html for `href="#"` and for icon buttons with no link, and fix them with one by-name prompt ("prototype links only, no visual changes"). Confirm the hrefs in the html; that is not the same as a click test.
- Timed auto-advance between separate screens landed on a blank page. For an auto-advancing flow ask for ONE new screen `<Flow> Prototype` holding the steps as in-page states.
- Say "keep the visual design identical; this flow only".

## Verify, never trust the reply
1. Look at the canvas: any screen turned white or changed?
2. Run Interact and watch auto-advance and animation.
3. The built-in browser does not deliver clicks inside Interact mode ("not dispatched", and Tab does not reach the controls). Do not spend time retrying: after one failure, offer a run in Claude in Chrome or ask the user to tap through, and say clicks were not verified.

## Deliver for developers
A motion table: element, trigger, from, to, duration, delay, easing; and a flow list: screen, action, destination, transition.
