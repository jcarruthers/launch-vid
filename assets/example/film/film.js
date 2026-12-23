// Shows every scene type once. A real film uses four to seven scenes, not all of them.
window.FILM = {
  name: 'paddle-example', brand: '../brand', shots: { 'boats.png': 1200 },
  scenes: [
    { type: 'sheet', for: 6, question: ['Who has', 'the red canoe?'], file: 'boats_NEW_v4 (2).xlsx', remarks: ['Somebody', 'does.'], pointAt: [2, 'Hired by'],
      columns: [{ name: 'Boat', w: 300 }, { name: 'Hired by', w: 280 }, { name: 'Back at', w: 200 }, { name: 'Notes', w: 420, wideOnly: true }],
      rows: [['Blue kayak', 'Tom', '15:30', ''], ['red canoe', '???|red', '2ish', 'ask Dave|amber'], ['Raft', 'Jo B', '#REF!|error', ''], ['green kayak', 'Mia', '16:00', 'paddle missing|amber'], ['Paddleboard 3', '', 'tbc|grey', ''], ['Canoe - red?', 'Asha', '14:00', 'same one?|red']] },
    { type: 'reveal', for: 2, text: 'Meet Paddle.' },
    { type: 'screen', for: 3.5, shot: 'boats.png', crop: [40, 75, 1120, 370], rows: [[75, 44.5], [119.5, 65], [184.5, 65], [249.5, 65], [314.5, 65], [379.5, 65.5]], heading: { icon: 'search', text: 'Every boat, right now' },
      pop: [{ t: 1.8, box: [936, 136, 63, 34] }], camera: [{ t: 0, box: [40, 75, 1120, 370] }] },
    { type: 'email', for: 4, heading: { icon: 'mail', text: 'Email reminders' }, subject: 'Red canoe is late', date: 'Today', title: 'One boat is late', item: 'Red canoe', detail: 'Hired by Asha P', chip: { text: 'Late', tone: 'bad' }, lines: ['Due back at 14:00', { text: '20 minutes late', tone: 'bad' }], button: 'Open the hire' },
    { type: 'chat', for: 5, question: 'Which boats are due back by 16:00?', note: 'Works with your AI assistant', answer: 'Three boats are due back by 16:00.', cards: [{ title: 'Red canoe', detail: 'Asha P', meta: '14:00', chip: { text: 'Late', tone: 'bad' } }, { title: 'Blue kayak', detail: 'Tom W', meta: '15:30', chip: { text: 'Out', tone: 'good' } }, { title: 'Green kayak', detail: 'Mia L', meta: '16:00', chip: { text: 'Out', tone: 'good' } }] },
    { type: 'points', for: 4.5, items: [{ icon: 'search', text: 'Find any boat' }, { icon: 'mail', text: 'Late boats emailed' }, { icon: 'phone', text: 'Works on your phone' }] },
    { type: 'end', for: 3, lead: 'Know where every boat is.' },
  ],
};
