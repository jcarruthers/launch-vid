// The screens to photograph. Run: node <skill>/scripts/capture.cjs <this folder>
module.exports = {
  base: 'http://127.0.0.1:3000',
  shots: [
    // { name: 'list.png', url: '/list', width: 1600, height: 1000,
    //   steps: async page => { await page.getByRole('button', { name: 'Filter' }).click(); },
    //   find: { rows: 'tbody tr', save: 'text=Save' } },   // positions are saved to shots/boxes.json
  ],
};
