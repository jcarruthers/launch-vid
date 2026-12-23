# Photographing the product

`capture.js` lists the screens. Each picture is taken at three times normal sharpness, so close-ups stay crisp.

```js
module.exports = {
  base: 'http://127.0.0.1:3000',
  shots: [{
    name: 'orders.png', url: '/orders', width: 1600, height: 1000,
    steps: async page => { await page.getByRole('button', { name: 'Late' }).click(); },
    find: { rows: 'tbody tr', save: 'text=Save' },
  }],
};
```

- `find` saves positions to `shots/boxes.json`. Copy camera boxes from there rather than judging by eye.
- Requests that could change data (anything except GET and HEAD) are blocked and listed. If a screen loads its data another way and comes up empty, take pictures from a local copy with sample data instead of removing the block.
- Use a full desktop width such as 1600. A narrow window can show the phone layout.
- Use sample data. Look closely for real names, emails, prices, test banners and out-of-date dates.
- Don't sign in for the person or handle passwords. Use a local or demo copy that needs none.
- Check that numbers and dates agree across all the pictures. Viewers pause and compare.
- Use photos the company owns or that are free to use, and keep a note of where they came from.
