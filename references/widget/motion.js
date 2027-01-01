const spring = {
  fastSpatial: { type: 'spring', stiffness: 800, damping: 33.94, mass: 1 },
  defaultSpatial: { type: 'spring', stiffness: 380, damping: 31.19, mass: 1 },
  slowSpatial: { type: 'spring', stiffness: 200, damping: 22.63, mass: 1 },
  fastEffects: { type: 'spring', stiffness: 3800, damping: 123.29, mass: 1 },
  defaultEffects: { type: 'spring', stiffness: 1600, damping: 80.00, mass: 1 },
  slowEffects: { type: 'spring', stiffness: 800, damping: 56.57, mass: 1 },
};

// Exact unit-mass step. Retargeting changes the goal without resetting velocity.
const reduced = matchMedia('(prefers-reduced-motion: reduce)');
function drive(initial, token, paint) {
  let value = initial, goal = initial, velocity = 0, frame, last;
  const decay = token.damping / 2;
  const frequency = Math.sqrt(Math.max(0, token.stiffness - decay ** 2));
  function tick(now) {
    const dt = Math.max(0, now - last) / 1000;
    last = now;
    const x = value - goal;
    const c = Math.cos(frequency * dt);
    const s = frequency ? Math.sin(frequency * dt) / frequency : dt;
    const envelope = Math.exp(-decay * dt);
    value = goal + envelope * (x * c + (velocity + decay * x) * s);
    velocity = envelope * (velocity * c - (decay * velocity + token.stiffness * x) * s);
    if (reduced.matches || (!frequency && x * (value - goal) <= 0) ||
        Math.max(Math.abs(value - goal), Math.abs(velocity)) < 0.001) {
      value = goal;
      velocity = frame = 0;
    } else frame = requestAnimationFrame(tick);
    paint(value);
  }
  return next => {
    if (next === goal) return;
    goal = next;
    if (!frame) tick(last = performance.now());
  };
}

const pressures = new WeakMap();
document.querySelectorAll('.btn,.icon-btn,.tool-btn,.choice-btn,.m3-btn-group__item,.m3-split__lead,.m3-split__trail').forEach(button => {
  const group = button.closest('.m3-btn-group');
  const toggle = button.hasAttribute('aria-pressed');
  const style = getComputedStyle(button);
  const radius = () => {
    const square = button.dataset.shape === 'square';
    const selected = button.getAttribute('aria-pressed') === 'true';
    return square !== selected ? parseFloat(style.getPropertyValue('--square')) : parseFloat(style.getPropertyValue("--height")) / 2;
  };
  const corner = drive(radius(), toggle ? spring.fastSpatial : spring.defaultEffects,
    value => button.style.borderRadius = value + 'px');
  const grow = group && drive(0, spring.fastSpatial, progress => {
    const count = group.children.length;
    if (count < 2) return;
    pressures.set(button, progress);
    const total = Array.from(group.children).reduce((sum, item) => sum + (pressures.get(item) || 0), 0);
    for (const item of group.children) {
      const own = pressures.get(item) || 0;
      item.style.flexGrow = 1 + 0.15 * (own - (total - own) / (count - 1));
    }
  });
  let pressed = false;
  function update(down) {
    pressed = down;
    corner(down ? parseFloat(style.getPropertyValue('--pressed')) : radius());
    if (grow) grow(Number(down));
  }
  button.addEventListener('pointerdown', event => {
    if (event.button || button.disabled) return;
    button.setPointerCapture(event.pointerId);
    update(true);
  });
  for (const event of ['pointerup', 'pointercancel', 'lostpointercapture']) {
    button.addEventListener(event, () => update(false));
  }
  button.addEventListener('blur', () => update(false));
  for (const type of ['keydown', 'keyup']) button.addEventListener(type, event => {
    if ([' ', 'Enter'].includes(event.key)) update(type === 'keydown');
  });
  if (toggle) new MutationObserver(() => update(pressed)).observe(button, {attributeFilter: ['aria-pressed']});
});

document.querySelectorAll('.m3-switch').forEach(control => {
  const thumb = control.querySelector('.m3-switch__thumb');
  const checked = () => Number(control.getAttribute('aria-checked') === 'true');
  const move = drive(checked(), spring.fastSpatial, progress => {
    const size = 16 + 8 * progress;
    const icon = thumb.querySelector('svg');
    if (icon) icon.style.transform = 'scale(' + (0.5 + progress / 2) + ')';
    thumb.style.width = thumb.style.height = size + 'px';
    const direction = control.matches(':dir(rtl)') ? -1 : 1;
    thumb.style.transform = 'translateX(' + direction * 16 * progress + 'px)';
  });
  new MutationObserver(() => move(checked())).observe(control, {attributeFilter: ['aria-checked']});
});

document.querySelectorAll('.filter-chip,.m3-chip[aria-pressed]').forEach(chip => {
  const selected = () => chip.getAttribute('aria-pressed') === 'true';
  const radius = () => selected() ? chip.offsetHeight / 2 : 8;
  const corner = drive(radius(), spring.fastSpatial, value => chip.style.borderRadius = value + 'px');
  new MutationObserver(() => corner(radius())).observe(chip, {attributeFilter: ['aria-pressed']});
});
