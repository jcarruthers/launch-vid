// The story. Each scene has a type and a length in seconds ("for"). Scene settings: references/scenes.md
// Any setting can be {wide: …, tall: …} when the two shapes need different values.
window.FILM = {
  name: 'my-film',
  brand: 'BRAND_FOLDER',
  shots: { /* 'screen.png': 1600   picture name: the page width it was captured at */ },
  scenes: [
    { type: 'words', for: 2, lines: ['One short', 'question?'] },
    { type: 'reveal', for: 2, text: 'The name.' },
    { type: 'end', for: 3 },
  ],
};
