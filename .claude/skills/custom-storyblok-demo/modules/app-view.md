# Module: App view (one content API for web, iOS, Android)

Read when the App view module is ticked. Which past demo repo holds a working copy of each piece is in local
`memory.md` (never named here).

## What it is

- `/app/<full_slug>`: a web page that renders the same story as the app, in iPhone + Android frames, plus a JSON
  tab showing the exact Content Delivery API payload. Added as a preview location ("App view") next to Web.
- Optional native app on the simulator (prefer Storyblok's official SDKs: Swift `StoryblokClient` + `StoryblokUI`,
  Kotlin `storyblok-compose`; no official Expo/React Native SDK). Say plainly it is not the prospect's stack.

## Native live preview: what does and does not work (2026-12-21)

- The Preview Bridge runs only in a browser page. A native app gets drafts on Save (`version=draft` + fresh `cv`),
  never keystrokes, and never click-to-edit. Say this upfront; engineers in the room will know.
- Live typing on the native app needs demo plumbing: the App view forwards every bridge edit to a relay; the app
  listens to the relay (SSE) and redraws; the relay streams simulator screenshots (`xcrun simctl io booted
  screenshot <file>`; `-` for stdout does not work) back into the App view next to the phones.
- **The editor's preview iframe has no `allow="local-network-access"`, so Chrome blocks it from calling
  `localhost`** (the built-in browser pane blocks it too: `ERR_BLOCKED_BY_CLIENT`). The relay must be reached over
  https: an ngrok tunnel (send `ngrok-skip-browser-warning` on every fetch; `<img>` can't, so pull frames with
  fetch + blob URLs). The simulator app itself can use `http://127.0.0.1` (no ATS exception needed).
- **Operator's call (2026-12-21): don't stream the simulator into the editor; it is too slow (2–3 frames/s).**
  Put a web copy of the native app's layout in the iPhone frame (port the SwiftUI views one to one: sizes,
  colours, fonts, floating tab bar) and show the real app in the simulator beside the browser. The relay
  keystroke push to the simulator is still worth keeping.
- (Superseded) Click-to-edit and scroll on the streamed picture worked (2026-12-21): the native app reports each block's
  frame (by `_uid`, normalised to the screen) to the relay, which sends it with each frame; the App view lays
  invisible `v-editable` boxes over the picture, so the editor's own click handling opens the block. Wheel over
  the picture → relay → the app scrolls (`ScrollPosition`, iOS 18). Show the stream inside the iPhone frame at
  the simulator's aspect ratio, so the boxes line up.
- Write the tunnel URL into a demo-only site-config field as a **draft** (the editor reads drafts), clear it on exit.
- **Opening a public tunnel needs the operator's explicit OK**: auto mode blocks it, and anyone with the URL can see
  the simulator and post content while it runs. Ask before, not after it fails.
- Test it in the editor (preview location = App view): type in a field, do not save, watch the native frame change,
  then clear the text and re-push the saved draft to the relay.

## Other options the SE team has used

- Streaming the real native app (e.g. Appetize.io JS SDK): needs a third-party account; the operator declined it once.
- Compose Multiplatform (storyblok-kotlin `samples/JetNewsCMP`): real Kotlin UI in the browser, so it can sit in the
  editor with the Bridge; the answer for Android. Needs Java + Android tooling.
- A prebuilt simulator app with a token setting, outside the editor (refresh on Save).

## Which blocks the app screen offers
Split section blocks into two block folders: "Sections · app + web" (blocks the native app and the App view draw)
and "Sections · web only". The app screen's body whitelists only the first; web pages allow both. Never let the
app body allow the nested-items folder. (2026-12-21: an operator added a nested item block to the app screen and
got "not supported in the app" rows, with no way to tell from the picker which blocks the app can draw.)

## Inline editing (Visual Editor, pre-release Dec 2026)
Works in demo spaces already: tag a text or image field with `data-blok-f="<field>"` inside the element that
carries the block's v-editable. Recipe from the SE team's `feat/inline-editing` branch of the default SE starter:
@storyblok/vue >= 11.5.1 (`editableField`), a `v-field` directive, and cancelling link clicks in the capture
phase inside the editor. No rich text yet. Clicking a tagged field shows a "<Field> · Edit" toolbar; typing on
the preview updates the form field. Never tag fields of another story (shared promo, site config).

## Several app screens
Give the app more than a home: a tab root per tab the demo uses (Home, Crea) plus pushed screens (category,
promo) at `<market>/app/<slug>`; link a card only when its screen exists (`cdn/links starts_with`). Market
versions need the master's `group_id` or the gate fails "every master page has a version in each market".

