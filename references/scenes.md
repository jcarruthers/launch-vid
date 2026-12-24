# Scenes

Every scene has `type` and `for` (seconds). Any setting can be `{ wide: …, tall: … }`. Positions are `[x, y, width, height]` in the page's own pixels, as saved in `shots/boxes.json`. Times inside a scene count from its start. List every picture in `shots: { 'name.png': pageWidth }`.

| Type | Use it for | Settings | Allow |
|---|---|---|---|
| `words` | A question or statement | `lines` (one or two), `label` (small line above), `size` | 2 to 3 s |
| `reveal` | A name landing. With `shot`, a screen climbs up under it | `text` (default "Meet Name."), `tagline`, `shot`, `crop` | 2 s, or 3.5 s with a screen |
| `screen` | A real screen | below | 3 to 5 s |
| `sheet` | The messy "before" | `file`, `columns` `[{name, w, wideOnly}]`, `rows`, `question`, `remarks` (one or two), `remarkAt`, `pointAt` `[row, 'Column name']` | 5 to 7 s |
| `email` | A message arriving | `heading`, `subject`, `date`, `title`, `item`, `detail`, `image`, `chip`, `lines`, `button` | 4 s |
| `chat` | Asking an assistant | `question`, `note`, `answer`, `cards` (up to 3: `title`, `detail`, `meta`, `image`, `chip`) | 5 to 7 s |
| `points` | Two to four short facts | `heading`, `items` `[{icon, text}]` | 3 to 5 s |
| `end` | The logo | `lead`, `url` | 3 s |

- `heading` is `{ icon, text }`. Icons: pin, mail, calendar, check, bell, file, search, users, phone, bolt. Add more as SVG paths in the brand's `icons`.
- `chip` is `{ text, tone }`, with tone `good`, `bad` or `warn`.
- In `sheet`, colour a cell with a bar: `'???|red'`. Marks: red, amber, error, grey. In the tall shape give it twelve or more rows, so it runs off the bottom and looks as endless as the real thing.
- `email`, `chat` and `sheet` are drawings, not photographs. Match the product's real wording, and tell the person they are drawn.
- `music` on any scene overrides the choice of `quiet`, `soft` (tune, no drums), `beat` or `end`.

## The phone safe area

The tall shape keeps its content in the middle, because phone apps can cut off the sides. `safe` in `film.js`, beside `scenes`, sets how large the content is drawn: `0.8` by default, or `1` to fill the frame for a place that never crops. It changes only the tall 4:5 film. The wide 16:9 film, for YouTube and websites, always fills its frame. Position things as if the whole frame were yours; the tools do the shrinking. Crops and camera boxes need no change.

Pictures wider than the crop run on past the safe area. That is fine, as long as nothing the viewer needs is out there. `check` tests headings, words, chips and logos, not text inside screenshots, so look at the shaded strips.

## The `screen` scene

- `shot`, `crop`: the picture and the part to show. Crop out menus.
- `heading`: say what we're looking at.
- `enter`: `rise` (default), `slide`, `up`, `tilt`, or `none` when it carries on from the scene before.
- `rows`: `[[y, height], …]`. The list builds row by row. The rows must cover the crop exactly, so take them from `boxes.json`.
- `camera`: `[{ t, box, move }]`. Each move finishes at `t` and takes `move` seconds (0.75 if left out). The first entry is the opening view.
- `focus`: `[{ t, box, until }]`. Fades everything except the box. Use this instead of an outline.
- `pop`: `[{ t, box, cover }]`. Hides a detail, then pops it in. `cover` is the background colour behind it.
- `cursor`: `[{ t, x, y, click }]`, and `pointer: 'arrow'` for an arrow instead of a hand. Arrive after the camera stops, or the viewer has to follow two things.

Common problems:

- **Words sliced in half at the edge:** start the camera box where a column or card starts.
- **Tiny text in tall:** give `crop` and `camera` a narrower `tall` box.
- **A detail that seems to belong to nothing:** keep its row's name in view when you zoom.
