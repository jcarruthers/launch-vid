---
name: launch-vid
description: Make short, polished product films (about 10 to 45 seconds) from a real product's own screens, with animated text, camera moves, motion blur and a soundtrack made in code. Use this whenever someone wants a launch video, feature announcement, product demo clip, teaser, changelog video, website hero loop, or a LinkedIn, YouTube or social video for software, even if they only say "show off this new feature" or "make something like our launch film". The style is fixed and the story is free. Not for editing camera footage, voice-over videos or videos of people.
---

# Launch vid

Make a film that looks designed, from the product's real screens. The look, motion, music and checks are ready-made. **The story is not.** Choose it fresh for each film, because a feature announcement built on a launch film's story feels like a rerun.

Everything is drawn in a web page that can show any moment on request, so films are repeatable and a one-word change is a one-word edit.

## What you need

- Node, and a copy of `playwright-core` already on the computer. If the tools can't find it, set `PLAYWRIGHT_CORE` to its path. Ask before installing anything.
- A Mac with Swift's command line tools and Python with numpy and scipy, for the finished video. `check` and `stills` work elsewhere.
- A **brand pack**: a folder named `launch-vid-brand` holding `brand.js` (name, colours, logo, font, words to avoid). Look for one in the project first. If there is none, copy `assets/brand.template.js` and fill it from the product's own site or code. Keep it in the company's project, never in this skill, because the skill may be shared.

## Steps

1. **Agree the story.** Read `references/stories.md`. Settle four things: who watches, the one thing they should remember, where it will be posted, and what must not be shown or claimed. Work out what you can from the project and ask only about the rest. Give the person the scene list in plain words, with timings, before you render.
2. **Start the folder.** `node scripts/film.cjs new <film folder> --brand <brand folder>`
3. **Photograph the product.** Fill in `capture.js` and run `node scripts/capture.cjs <film folder>`. It blocks requests that would change data. See `references/capture.md`. Look at every picture before using it.
4. **Write `film.js`.** The scene types and settings are in `references/scenes.md`. `assets/example/` shows each type once, for a made-up company.
5. **Check, then look.** `film.cjs check <folder>` finds unreadable timing, words cut off, banned words and missed beats. `film.cjs stills <folder>` makes one picture sheet per shape. Read both sheets, wide and tall. Fix and repeat. This takes seconds; a render takes a minute or more.
6. **Render.** `film.cjs render <folder>` makes 16:9 (1920×1080) and 4:5 (1080×1350) films with covers. Then read `finished-wide.png` and `finished-tall.png`, which come from the finished files.
7. **Hand over.** Give the films and covers. Say what was drawn rather than photographed, and any claim the person should confirm. You can't hear the music or watch it move, so say that and ask them to play it once with sound.

Useful extras: `--web` makes a small file for a website; `--from 6 --to 9 --silent` cuts a short silent loop; `--shape tall` makes one shape; `--at 1,2.5` picks the moments for stills.

## What makes these films work

These came from many rounds of real feedback. The reasons matter more than the rules.

- **It must work with the sound off.** Most people in a feed never turn it on, so every point needs words or a screen that explains itself.
- **One idea per scene.** If a scene needs two headings, it is two scenes.
- **Say what we're looking at.** A screen or email with no heading leaves people guessing. Two or three words are enough: "Email reminders".
- **Guide the eye with camera, focus fade and pointer.** Don't draw coloured outlines or rings; they look like a support article.
- **Don't show similar screens back to back.** The second one looks like a mistake. Zoom into a detail or change the kind of scene.
- **Fill the frame.** Crop away menus and empty margins. In the tall shape, crop to fewer columns so text stays readable on a phone.
- **Never leave a silence before the beat.** It sounds like a fault. The music builds into it for you.
- **Cut on the half second.** The music runs at 120 beats a minute, so scenes that start on a half second land on the beat.
- **Be honest.** Use real screens and only claims the product keeps. Don't use other companies' logos without permission. If you correct something in a picture, tell the person, since the product may need the same fix.
- **Hide real people's data.** Film sample data, not a live customer account.
- **Keep clear of the edges in tall.** LinkedIn's phone app fills a taller card and cuts about 120 of 1080 pixels off each side (measured on an iPhone, December 2026). LinkedIn's help says to keep edges clear but gives no sizes. The tall shape is therefore drawn at 77%, and the background still fills the frame. The shaded strips on the tall picture sheets show what may be lost; they are not in the film.
- **Hold the logo.** Give the end scene three seconds.

## When someone gives feedback

Change that thing and keep the rest, then show stills of the changed scenes before you render again. If they dislike a scene twice, try another scene type instead of adjusting it a third time. If a comment would apply to every film for that brand, offer to add it to the brand pack.
