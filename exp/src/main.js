import { animate, createTimeline, cubicBezier, utils } from 'animejs';

// Editable visual settings on the card element itself.
utils.set('.card', {
  id: 'Card style',
  '--card-color': '#1b2233', // Card background color.
  '--accent-color': '#5b8cff', // Dot accent color.
  '--card-radius': { to: 20, min: 0, max: 48, step: 1 }, // Corner radius, in px.
});

// Continuous pulse on the dot.
animate('.dot', {
  id: 'Dot pulse',
  scale: { from: 1, to: 1.45 },
  opacity: { from: 0.55, to: 1 },
  duration: 900,
  alternate: true,
  loop: true,
  ease: 'inOut(2.5)',
});

// Looping entrance sequence for the card and its text.
const entrance = createTimeline({
  id: 'Card entrance',
  autoplay: true,
  loop: true,
  loopDelay: 400,
});

entrance.add('.card', {
  id: 'Card rise',
  y: { from: 32, to: 0 },
  opacity: { from: 0, to: 1 },
  duration: 700,
  ease: cubicBezier(0.2, 0.8, 0.2, 1),
}, 0);

entrance.add('.title', {
  id: 'Title fade',
  y: { from: 12, to: 0 },
  opacity: { from: 0, to: 1 },
  duration: 450,
  ease: 'out(3)',
}, 200);

entrance.add('.subtitle', {
  id: 'Subtitle fade',
  y: { from: 10, to: 0 },
  opacity: { from: 0, to: 1 },
  duration: 450,
  ease: 'out(3)',
}, 320);

entrance.label('Hold', '+=1200');

entrance.add('.card', {
  id: 'Card settle',
  scale: { from: 1, to: 0.98 },
  duration: 400,
  ease: 'inOut(2)',
}, 'Hold');

entrance.init();
