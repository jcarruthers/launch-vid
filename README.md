# Launch vid

A Claude Code skill that makes short, polished product films from your product's real screens: launch films, feature announcements, teasers and silent website loops.

The style, animations and music are ready-made. The story is new each time.

![Nine moments from the example film, for a made-up boat hire company](docs/example.jpg)

## What you get

- A 16:9 film (1920×1080) and a 4:5 film (1080×1350), with a cover picture for each
- Animated text, camera moves, a pointer and motion blur
- A soundtrack made in code, with no samples
- A tall film that keeps its content clear of the sides, which LinkedIn's phone app cuts off
- Checks for text that is cut off, too quick to read or on your list of words to avoid

## What you need

- [Claude Code](https://claude.com/claude-code)
- Node, and [playwright-core](https://www.npmjs.com/package/playwright-core) with Chrome or Playwright's Chromium
- For the finished video: a Mac with Apple's command line tools (`xcode-select --install`), and numpy and scipy for `/usr/bin/python3`

Previews and checks don't need the Mac-only tools, but they have only been tested on a Mac.

## Install

```bash
git clone https://github.com/jcarruthers/launch-vid.git ~/.claude/skills/launch-vid
```

If the tools can't find `playwright-core`, set `PLAYWRIGHT_CORE` to the full path of your copy.

## Make a film

1. Ask Claude: "Set up our launch-vid brand pack from our website." Check the colours, logo and font.
2. Ask for a film: "Make a 20-second film about our new export feature."
3. Agree the story, look at the stills, then let it render.

Your brand pack is a folder named `launch-vid-brand` in your own project. It holds your name, web address, logo, colours, font and words to avoid. [brand.template.js](assets/brand.template.js) shows every setting.

## Good to know

- Film sample data, never real customers' details.
- The screen capture tool blocks requests that would change data, but use a local or demo copy of your product anyway.
- The email, chat and spreadsheet scenes are drawings. Make sure they match what your product really does.
- It is designed for light backgrounds and a square logo beside the name. Wide wordmarks and dark backgrounds are not supported yet.
- Play every film once with the sound on before you post it. Claude can't hear it.

## More

- [SKILL.md](SKILL.md): the steps Claude follows
- [Choosing a story](references/stories.md)
- [Scenes and settings](references/scenes.md)
- [Photographing your product](references/capture.md)
