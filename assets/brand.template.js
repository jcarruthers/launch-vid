// The brand pack. Keep it with the company's own files, not inside the skill, because the skill may be shared.
window.BRAND = {
  name: 'Your product',
  url: 'example.com',
  font: { family: 'Inter', link: 'https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=block' }, // or { family, file: 'Brand.woff2' } with the file in this folder,
  logo: { svg: '<svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.2"><circle cx="12" cy="12" r="8"/></svg>', radius: 0.22 }, // or { image: 'logo.png' }
  colours: { ink: '#1E1B2E', soft: '#5b5568', accent: '#7C3AED', onAccent: '#ffffff', ground: '#F8F5FE', glows: ['#E3DAFA', '#F7E1F5', '#DDE6FC'] },
  avoid: ['guaranteed'], // words and claims the check should catch
};
