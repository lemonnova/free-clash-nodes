(() => {
  'use strict';
  const world = document.getElementById('world');
  const orb = document.getElementById('orb');
  const poster = document.getElementById('globePoster');
  const fabric = document.getElementById('globe');
  const canvas = document.getElementById('routes');
  const marks = document.getElementById('marks');
  const controls = document.getElementById('earthControls');
  const motion = document.getElementById('motion');
  const reset = document.getElementById('orient');
  const cruise = document.getElementById('cruise');
  const dial = world.querySelector('.atmosphere');
  const ctx = canvas.getContext('2d');
  if (!ctx) return;
  const still = document.createElement('canvas');
  const lines = still.getContext('2d');
  const reduced = matchMedia('(prefers-reduced-motion: reduce)');
  const degree = Math.PI / 180;
  const tau = 2 * Math.PI;
  const distance = 5.8;
  const focus = Math.sqrt(distance * distance - 1);
  const latitude = 22 * degree;
  const tilt = -17 * degree;
  const home = 83;
  const sinLat = Math.sin(latitude),
    cosLat = Math.cos(latitude);
  const sinTilt = Math.sin(tilt),
    cosTilt = Math.cos(tilt);
  const colors = ['#ff4b1e', '#d54318', '#f54b1a', '#e64c1d'];
  let longitude = home;
  let regions = [];
  let pins = [];
  let arcs = [];
  let width = 0;
  let scale = 1;
  let offset = 0;
  let frame = 0;
  let elapsed = 0;
  let lastTime = 0;
  let preferStill = reduced.matches;
  let paused = preferStill;
  let visible = true;
  let highlighted = '';
  let drag = null;
  let renderFrame = 0;
  let requested = home;
  let flight = null;
  let tour = null;
  let drawingRoutes = false;
  const details = document.getElementById('detailsDialog');
  const full = document.getElementById('panorama');
  const expand = document.getElementById('expandWorld');
  const close = document.getElementById('closeWorld');
  const select = document.getElementById('pickPlace');
  const readout = document.getElementById('placeReadout');
  const more = document.getElementById('placeMore');
  const stage = document.getElementById('skyStage');
  const anchor = document.createComment('home globe');
  world.before(anchor);
  let picked = '';
  let homeView;
  function syncCruise() {
    if (!cruise) return;
    cruise.hidden = regions.length < 2;
    cruise.setAttribute('aria-pressed', String(!!tour));
    cruise.querySelector('span').textContent = tour ? '停止巡航' : '环球巡航';
    cruise.title = tour ? '停止自动旋转，停留在当前视角' : '依次查看本轮覆盖的地区';
    world.classList.toggle('cruising', !!tour);
    readout.setAttribute('aria-live', tour ? 'off' : 'polite');
  }
  function endTour() {
    if (!tour) return;
    const restorePause = tour.wasPaused && !paused;
    tour = null;
    stopFlight();
    if (!full.open) picked = '';
    syncCruise();
    layout();
    if (restorePause) {
      paused = true;
      play();
    }
  }
  // Use the visible map's own clock. A loading atlas, a hidden tab or a dialog
  // never consumes the time the reader has to inspect a stop.
  function visitStop() {
    tour.restUntil = 0;
    centerRegion(regions[tour.index].code);
    tour.index = (tour.index + 1) % regions.length;
  }
  cruise?.addEventListener('click', () => {
    if (tour) return endTour();
    if (regions.length < 2) return;
    const first = regions.findIndex((r) => Math.abs(shortArc(r.lon - longitude)) > 35);
    tour = { index: first < 0 ? 0 : first, restUntil: 0, wasPaused: paused };
    paused = false;
    syncCruise();
    visitStop();
    play();
  });
  function showPick() {
    const region = regions.find((p) => p.code === picked);
    if (!region) return;
    select.value = region.code;
    readout.textContent = region.count + ' 条';
    if (region.delay != null) readout.textContent += ' · 最低 ' + region.delay + ' ms';
    if (region.speed != null) readout.textContent += ' · 最高 ' + region.speed.toFixed(2) + ' MB/s';
    more.textContent = '查看' + region.name + '线路 →';
  }
  function centerRegion(code) {
    const chosen = regions.find((p) => p.code === code);
    if (!chosen) return;
    picked = chosen.code;
    showPick();
    flyTo(chosen.lon);
  }
  function openWorld() {
    if (!regions.length || !full.showModal) return;
    endTour();
    stopFlight();
    homeView = { longitude: requested, picked };
    full.showModal();
    stage.append(world, controls);
    if (!picked) {
      const region = pins.find((p) => p.label) || regions[0];
      picked = region.code;
    }
    showPick();
    resize();
    // A sparse release can have all its regions on the far side of the Earth.
    if (!pins.some((p) => p.code === picked && p.label)) centerRegion(picked);
    play();
  }
  function restoreWorld() {
    if (!homeView) return;
    endTour();
    stopFlight();
    drag = null;
    anchor.after(world, controls);
    picked = homeView.picked;
    requested = homeView.longitude;
    homeView = null;
    updateView();
    resize();
    play();
    expand.focus({ preventScroll: true });
  }
  select.addEventListener('change', () => {
    const code = select.value;
    endTour();
    centerRegion(code);
  });
  more.addEventListener('click', () => {
    const code = picked;
    endTour();
    document.dispatchEvent(new CustomEvent('nodepool:region', { detail: code }));
  });
  document.addEventListener('nodepool:measured', showPick);
  expand.addEventListener('click', openWorld);
  close.addEventListener('click', () => full.close());
  full.addEventListener('close', restoreWorld);

  // Project a regional reference point using the camera of the initial WebP.
  function project(point) {
    const phi = point.lat * degree;
    const phiCos = Math.cos(phi);
    const delta = (point.lon - longitude) * degree;
    const east = phiCos * Math.sin(delta);
    const forward = phiCos * Math.cos(delta);
    const north = Math.sin(phi) * cosLat - forward * sinLat;
    const depth = Math.sin(phi) * sinLat + forward * cosLat;
    const factor = focus / (distance - depth);
    return {
      ...point,
      x: (0.5 + (east * cosTilt + north * sinTilt) * factor * 0.5) * width,
      y: (0.5 + (east * sinTilt - north * cosTilt) * factor * 0.5) * width,
      depth,
    };
  }

  // Only load and project the panoramic atlas when a visitor turns the globe.
  // With a fixed latitude every pixel keeps the same row and shading on each turn.
  let texture = null;
  let surface = null;
  const view = fabric.getContext('2d');
  function prepareTexture() {
    if (texture) return texture;
    const data = new Image();
    const ready = new Promise((resolve, reject) => {
      data.onload = resolve;
      data.onerror = reject;
      data.src = './assets/night-atlas.webp?v=4';
    });
    texture = ready
      .then(() => data.decode?.())
      .then(async () => {
        const atlas = document.createElement('canvas');
        const atlasWidth = Math.min(innerWidth < 780 ? 2560 : 4096, data.naturalWidth);
        atlas.width = atlasWidth;
        atlas.height = atlasWidth / 2;
        const reader = atlas.getContext('2d', { willReadFrequently: true });
        reader.drawImage(data, 0, 0, atlas.width, atlas.height);
        const pixels = reader.getImageData(0, 0, atlas.width, atlas.height).data;
        const size = Math.min(960, Math.round(Math.max(570, width) * Math.min(devicePixelRatio || 1, 1.4)));
        fabric.width = fabric.height = size;
        const lookup = new Uint32Array(size * size);
        const shade = new Uint8ClampedArray(size * size);
        const tint = new Uint8ClampedArray(size * size * 3);
        const output = view.createImageData(size, size);
        const target = output.data;
        let sliceStart = performance.now();
        for (let j = 0; j < size; j++) {
          // Keep the close button and selection responsive during projection.
          if (j % 16 === 0 && performance.now() - sliceStart > 12) {
            if (window.scheduler?.yield) await window.scheduler.yield();
            else await new Promise((resolve) => setTimeout(resolve, 0));
            sliceStart = performance.now();
          }
          const v = ((j + 0.5) * 2) / size - 1;
          for (let i = 0; i < size; i++) {
            const u = ((i + 0.5) * 2) / size - 1;
            const square = u * u + v * v;
            if (square > 1) continue;
            const n = j * size + i;
            const normal = Math.sqrt(1 - square);
            const t = (distance - normal) / (1 + square / (focus * focus));
            const x = (u * t) / focus,
              y = (v * t) / focus,
              z = distance - t;
            const east = x * cosTilt + y * sinTilt,
              north = x * sinTilt - y * cosTilt;
            const phi = Math.asin(Math.max(-1, Math.min(1, north * cosLat + z * sinLat)));
            const lam = Math.atan2(east, z * cosLat - north * sinLat);
            const row = Math.min(atlas.height - 1, Math.floor((0.5 - phi / Math.PI) * atlas.height));
            const col = Math.floor((lam / tau + 0.5) * atlasWidth);
            lookup[n] = row * atlasWidth + col;
            // Match the light, horizon and graphite ink of the pre-rendered cover.
            const sun = Math.max(0, Math.min(1, -u * 0.6 - v * 0.65 + normal * 0.51));
            const depth = Math.max(0, Math.min(1, 0.66 + (u * 0.52 + v * 0.46 - normal * 0.56) * 0.94));
            const edge = 1 - Math.sqrt(square);
            const rim = Math.exp(-edge * 62);
            const shadow =
              0.87 * Math.max(0, depth * depth * (3 - 2 * depth) * 0.86 + 0.12 * rim - 0.06 * sun);
            const light = 0.9 * Math.exp(-edge * 5.2) * sun * sun + 0.2 * rim;
            shade[n] = 255 * (1 - shadow);
            tint[n * 3] = shadow * 15 + light * 64;
            tint[n * 3 + 1] = shadow * 18 + light * 63;
            tint[n * 3 + 2] = shadow * 18 + light * 58;
            target[n * 4 + 3] = 255;
          }
        }
        return (angle) => {
          const shift = Math.round((((angle / 360) % 1) + 1) * atlasWidth);
          for (let n = 0; n < lookup.length; n++) {
            if (!target[n * 4 + 3]) continue;
            const index = lookup[n];
            const col = index % atlasWidth;
            const at = 4 * (index - col + ((col + shift) % atlasWidth));
            const weight = shade[n] / 255;
            target[n * 4] = pixels[at] * weight + tint[n * 3];
            target[n * 4 + 1] = pixels[at + 1] * weight + tint[n * 3 + 1];
            target[n * 4 + 2] = pixels[at + 2] * weight + tint[n * 3 + 2];
          }
          view.putImageData(output, 0, 0);
        };
      })
      .then((draw) => {
        surface = draw;
        orb.classList.remove('waiting');
        if (requested !== home) updateView();
      })
      .catch(() => {
        texture = null;
        if (!orb.classList.contains('waiting')) return;
        orb.classList.remove('waiting');
        const wasTouring = !!tour;
        endTour();
        if (full.open) readout.textContent = '地图暂时无法旋转，仍可查看所选地区的线路。';
        else if (wasTouring) {
          document.dispatchEvent(new Event('nodepool:atlas-unavailable'));
        } else if (requested !== home) document.getElementById('nodes').scrollIntoView();
        requested = longitude;
      });
    return texture;
  }

  function updateView() {
    cancelAnimationFrame(renderFrame);
    renderFrame = 0;
    if (!surface && requested !== home) {
      orb.classList.add('waiting');
      prepareTexture();
      return;
    }
    orb.classList.remove('waiting');
    longitude = requested;
    dial.style.transform = 'scale(1.087) rotate(' + (longitude - home) + 'deg)';
    if (longitude !== home) surface(longitude);
    fabric.hidden = longitude === home;
    poster.hidden = longitude !== home;
    layout();
  }
  function turn(angle) {
    requested = angle;
    if (!renderFrame) renderFrame = requestAnimationFrame(updateView);
  }
  function stopFlight() {
    if (!flight) return;
    cancelAnimationFrame(flight.frame);
    flight = null;
    orb.classList.remove('waiting');
  }
  function shortArc(degrees) {
    return (((degrees % 360) + 540) % 360) - 180;
  }
  async function flyTo(angle, coast = false) {
    stopFlight();
    cancelAnimationFrame(renderFrame);
    renderFrame = 0;
    requested = longitude;
    if (angle === longitude) {
      updateView();
      return;
    }
    // Cancelling a frame alone cannot cancel a pending image decode.
    const move = { frame: 0 };
    flight = move;
    if (!surface) {
      orb.classList.add('waiting');
      await prepareTexture();
    }
    if (flight !== move) return;
    if (!surface || drag) return stopFlight();
    const from = longitude;
    const arc = shortArc(angle - from);
    const start = performance.now();
    const duration = coast ? 450 : tour ? 850 + Math.abs(arc) * 7 : 420 + Math.abs(arc) * 3.3;
    let nextFrame = start;
    function advance(time) {
      // Keep high-refresh displays from projecting a million pixels 120+ times
      // per second. Time, not the number of frames drawn, controls the flight.
      if (time < nextFrame - 1 && !paused && !preferStill) {
        move.frame = requestAnimationFrame(advance);
        return;
      }
      nextFrame = Math.max(time, nextFrame + 1000 / 60);
      const step = paused || preferStill ? 1 : Math.min(1, Math.max(0, (time - start) / duration));
      const eased = coast ? 1 - (1 - step) ** 3 : step * step * (3 - 2 * step);
      requested = step === 1 ? angle : from + arc * eased;
      updateView();
      if (step < 1) move.frame = requestAnimationFrame(advance);
      else flight = null;
    }
    move.frame = requestAnimationFrame(advance);
  }
  orb.addEventListener('pointerdown', (event) => {
    if (!event.isPrimary || event.button !== 0) return;
    endTour();
    stopFlight();
    drag = { id: event.pointerId, x: event.clientX, lon: longitude, time: event.timeStamp, velocity: 0 };
    orb.setPointerCapture(event.pointerId);
  });
  orb.addEventListener('pointermove', (event) => {
    if (event.pointerId !== drag?.id) return;
    if (Math.abs(event.clientX - drag.x) < 3 && requested === drag.lon) return;
    const angle = drag.lon - ((event.clientX - drag.x) * 148) / width;
    const dt = event.timeStamp - drag.time;
    const speed = (angle - requested) / Math.max(dt, 8);
    drag.velocity = dt > 80 ? 0 : 0.4 * drag.velocity + 0.6 * speed;
    drag.time = event.timeStamp;
    turn(angle);
  });
  orb.addEventListener('pointerup', (event) => {
    if (event.pointerId !== drag?.id) return;
    const { velocity, time } = drag;
    drag = null;
    if (paused || preferStill || !surface || event.timeStamp - time > 70 || Math.abs(velocity) < 0.06) return;
    if (renderFrame) updateView();
    flyTo(longitude + Math.max(-55, Math.min(55, velocity * 150)), true);
  });
  orb.addEventListener('lostpointercapture', (event) => {
    if (event.pointerId === drag?.id) drag = null;
  });
  orb.addEventListener('keydown', (event) => {
    if (!['ArrowRight', 'ArrowLeft', 'Home'].includes(event.key)) return;
    event.preventDefault();
    endTour();
    stopFlight();
    if (event.key === 'Home') turn(home);
    else turn(requested + (event.key === 'ArrowRight' ? 25 : -25));
  });
  reset.addEventListener('click', () => {
    endTour();
    picked = full.open ? regions.find((p) => p.code === 'SG')?.code || regions[0].code : '';
    highlighted = '';
    showPick();
    flyTo(home);
  });

  // Layout the largest visible regions first. Close neighbors share space on
  // the globe but every region remains available in the list below it.
  function regionButton(item) {
    const button = document.createElement('button');
    button.type = 'button';
    button.className = 'pin-button';
    button.textContent = item.name;
    const number = document.createElement('span');
    number.textContent = item.count;
    button.append(number);
    button.setAttribute('aria-label', '查看' + item.name + '的' + item.count + '条普通线路');
    button.title = '查看' + item.name + '实测';
    button.addEventListener('click', () => {
      endTour();
      if (full.open) {
        stopFlight();
        picked = item.code;
        showPick();
        layout();
        return;
      }
      document.dispatchEvent(new CustomEvent('nodepool:region', { detail: item.code }));
    });
    function glow(code) {
      highlighted = code;
      paintBase();
      paint();
    }
    button.addEventListener('pointerenter', () => glow(item.code));
    button.addEventListener('focus', () => glow(item.code));
    button.addEventListener('pointerleave', () => glow(''));
    button.addEventListener('blur', () => glow(''));
    marks.append(button);
    return button;
  }
  function distanceTo(a, b) {
    return Math.hypot(a.x - b.x, a.y - b.y);
  }
  function layout() {
    if (!width) return;
    const mobile = innerWidth <= 660;
    const box = world.getBoundingClientRect();
    const hero = world.parentElement.getBoundingClientRect();
    const copy = world.parentElement.querySelector('.hero-copy')?.getBoundingClientRect();
    const buttons = controls.getBoundingClientRect();
    const bottom = hero.bottom - box.top;
    const bounds = {
      left: Math.max(12, mobile || !copy ? 12 : copy.right + 24) - box.left,
      right: innerWidth - box.left - 15,
    };
    pins = regions.map(project).filter((p) => p.depth > 1 / distance && p.y < bottom + 30);
    if (full.open && !flight && pins.length && !pins.some((p) => p.code === picked)) {
      picked = pins.reduce((a, b) => (a.depth > b.depth ? a : b)).code;
      showPick();
    }
    if (picked) pins.sort((a, b) => Number(b.code === picked) - Number(a.code === picked));
    const placed = [];
    const active = [];
    for (const pin of pins) {
      if (pin.y > bottom - 8 || pin.x < bounds.left - 10 || pin.x > bounds.right + 20) continue;
      if (active.some((other) => distanceTo(pin, other) < Math.max(24, width * 0.078))) continue;
      if (active.length >= (full.open ? 7 : mobile ? 3 : 4)) break;
      const half = pin.name.length * 6.2 + 24;
      const low = pin.y > buttons.top - box.top - 32;
      const left = pin.x < width * 0.42 || low;
      const hasRoom = pin.x - half * 2 - 14 >= bounds.left;
      const align = (left && hasRoom) || pin.x + 2 * half + 14 > bounds.right ? -1 : 1;
      const x = Math.max(bounds.left + half, Math.min(bounds.right - half, pin.x + align * (half + 14)));
      const touchesButtons =
        x + half + 8 >= buttons.left - box.left && x - half - 8 <= buttons.right - box.left;
      const safeBottom = touchesButtons ? buttons.top - box.top - 29 : bottom - 42;
      const captionSpace = mobile ? 31 : 23;
      let y = Math.max(22, Math.min(safeBottom, pin.y - captionSpace));
      // Clustered exits on a small map can share the same side of the dial.
      const crowded = (at) =>
        placed.some((p) => Math.abs(at - p.y) < 47 && Math.abs(x - p.x) < half + p.half + 12);
      if (crowded(y)) y = Math.min(safeBottom, pin.y + captionSpace);
      if (x + half > bounds.right || y > bottom - 32 || Math.hypot(pin.x - x, pin.y - y) < half - 2) continue;
      if (crowded(y)) continue;
      placed.push({ x, y, half });
      pin.label = { x, y };
      pin.button.style.left = x + 'px';
      pin.button.style.top = y + 'px';
      active.push(pin);
    }
    for (const region of regions) {
      region.button.classList.toggle('chosen', region.code === picked);
      region.button.hidden = !active.some((pin) => pin.code === region.code);
    }
    const hubs = [];
    for (const pin of [...active, ...pins]) {
      if (hubs.every((other) => distanceTo(pin, other) > width * 0.075)) hubs.push(pin);
      if (hubs.length >= 7) break;
    }
    arcs = [];
    for (let i = 0; i < hubs.length; i++) {
      for (let j = i + 1; j < hubs.length; j++) {
        if (i >= 3 || arcs.length >= 10) continue;
        let a = hubs[i],
          b = hubs[j];
        if (a.x > b.x) [a, b] = [b, a];
        const length = distanceTo(a, b);
        if (length < width * 0.14) continue;
        const side = j === 3 && i === 0 ? -1 : 1;
        const sweep = Math.abs(a.x - b.x) > width * 0.6 && Math.max(a.y, b.y) < width * 0.34;
        const height = length * (sweep ? 0.82 : 0.34 + ((i + j * 2) % 4) * 0.105) * side;
        const x = (a.x + b.x) / 2 + ((b.y - a.y) / length) * height;
        const y = (a.y + b.y) / 2 - ((b.x - a.x) / length) * height;
        arcs.push({ a, b, x, y, color: colors[arcs.length % colors.length] });
      }
    }
    paintBase();
    paint();
  }
  function dot(context, x, y, r, fill) {
    context.beginPath();
    context.arc(x, y, r, 0, tau);
    context.fillStyle = fill;
    context.fill();
  }
  function mapInk() {
    return document.documentElement.dataset.theme === 'ink' ? '#eae5d6' : '#3a403b';
  }
  document.addEventListener('nodepool:palette', () => {
    if (!width) return;
    paintBase();
    paint();
  });
  function paintBase() {
    lines.clearRect(-offset, -offset, width + offset * 2, width + offset * 2);
    lines.save();
    lines.lineCap = 'round';
    // Clip the far side of the orbit against the disc, so the dial remains legible.
    const ink = mapInk();
    lines.save();
    lines.translate(width / 2, width / 2);
    lines.rotate(-0.43);
    lines.beginPath();
    lines.rect(-width, -width, width * 2, width * 2);
    lines.moveTo(width / 2, 0);
    lines.arc(0, 0, width / 2, 0, tau);
    lines.clip('evenodd');
    lines.strokeStyle = ink;
    lines.lineWidth = 0.9;
    lines.globalAlpha = 0.44;
    lines.beginPath();
    lines.ellipse(0, 0, width * 0.673, width * 0.205, 0, 0, tau);
    lines.stroke();
    lines.setLineDash([1, 6]);
    lines.beginPath();
    lines.ellipse(0, 0, width * 0.69, width * 0.219, 0, 0, tau);
    lines.stroke();
    lines.restore();
    arcs.forEach((arc, index) => {
      const { a, b, x, y, color } = arc;
      const hot = highlighted && (a.code === highlighted || b.code === highlighted);
      lines.beginPath();
      lines.moveTo(a.x, a.y);
      if (drawingRoutes) {
        // Split the actual quadratic so the ink stays on the projected path.
        const t = Math.max(0, Math.min(1, (elapsed - index * 58) / 640));
        const progress = 1 - (1 - t) ** 2;
        const end = arcPoint(arc, progress);
        lines.quadraticCurveTo(a.x + (x - a.x) * progress, a.y + (y - a.y) * progress, end.x, end.y);
      } else lines.quadraticCurveTo(x, y, b.x, b.y);
      lines.globalAlpha = highlighted ? (hot ? 1 : 0.19) : index < 4 ? 0.97 : 0.73;
      lines.strokeStyle = color;
      lines.lineWidth = hot ? 2.5 : index < 4 ? 1.55 : 1.05;
      lines.stroke();
    });
    lines.restore();
    for (const pin of pins) {
      const { x, y, label, code } = pin;
      lines.save();
      if (label) {
        lines.beginPath();
        lines.moveTo(x, y);
        lines.lineTo(label.x, label.y);
        lines.lineWidth = 1;
        lines.strokeStyle = '#f55425';
        lines.stroke();
      }
      const radius = label ? 4.5 : 2.65;
      dot(lines, x, y, radius + 1.6, '#fff8e4');
      dot(lines, x, y, radius, '#f44010');
      if (label) {
        lines.beginPath();
        lines.arc(x, y, radius * 2.18, 0, tau);
        lines.strokeStyle = '#ff4a14';
        lines.lineWidth = highlighted === code ? 2 : 1;
        lines.stroke();
      }
      lines.restore();
    }
  }
  function arcPoint(arc, t) {
    const s = 1 - t;
    return {
      x: s * s * arc.a.x + 2 * s * t * arc.x + t * t * arc.b.x,
      y: s * s * arc.a.y + 2 * s * t * arc.y + t * t * arc.b.y,
    };
  }
  function satellites() {
    const rx = width * 0.673;
    const ry = width * 0.205;
    ctx.save();
    ctx.translate(width / 2, width / 2);
    ctx.rotate(-0.43);
    // Hide the path behind the globe. The graphite counterweight follows
    // the same ellipse, a quarter turn behind the vermilion marker.
    ctx.beginPath();
    ctx.rect(-width, -width, width * 2, width * 2);
    ctx.moveTo(width / 2, 0);
    ctx.arc(0, 0, width / 2, 0, tau);
    ctx.clip('evenodd');
    const angle = elapsed * 0.00046 - 0.48;
    const x = rx * Math.cos(angle);
    const y = ry * Math.sin(angle);
    ctx.lineWidth = 1.65;
    ctx.strokeStyle = '#f8521e';
    ctx.beginPath();
    ctx.ellipse(0, 0, rx, ry, 0, angle - 0.26, angle);
    ctx.stroke();
    dot(ctx, x, y, 4.8, '#fff8e4');
    dot(ctx, x, y, 3.6, '#f54818');
    dot(ctx, rx * Math.sin(angle), -ry * Math.cos(angle), 2.9, mapInk());
    ctx.restore();
  }
  function paint() {
    ctx.setTransform(1, 0, 0, 1, 0, 0);
    ctx.clearRect(0, 0, canvas.width, canvas.height);
    ctx.drawImage(still, 0, 0);
    ctx.setTransform(scale, 0, 0, scale, offset * scale, offset * scale);
    ctx.save();
    satellites();

    arcs.forEach((arc, i) => {
      if (drawingRoutes && elapsed < 640 + 58 * i) return;
      if (highlighted && highlighted !== arc.a.code && highlighted !== arc.b.code) return;
      const cycle = (elapsed / (3400 + i * 350) + 0.16 + i * 0.333) % 1;
      const direction = i % 2 ? -1 : 1;
      const t = direction === 1 ? cycle : 1 - cycle;
      const point = arcPoint(arc, t);
      const end = arcPoint(arc, Math.max(0, Math.min(1, t - direction * 0.17)));
      const trail = ctx.createLinearGradient(end.x, end.y, point.x, point.y);
      trail.addColorStop(0, arc.color + '00');
      trail.addColorStop(1, '#ff6021');
      ctx.beginPath();
      ctx.moveTo(end.x, end.y);
      for (let j = 9; j >= 0; j--) {
        const tail = arcPoint(arc, Math.min(1, Math.max(0, t - direction * j * 0.017)));
        ctx.lineTo(tail.x, tail.y);
      }
      ctx.strokeStyle = trail;

      ctx.lineWidth = i < 4 ? 2 : 1.2;
      ctx.stroke();
      dot(ctx, point.x, point.y, i < 4 ? 3.3 : 2.4, '#f54b1a');
      dot(ctx, point.x, point.y, i < 4 ? 1.6 : 1.1, '#fffae8');
    });

    for (let i = 0; i < pins.length; i++) {
      const pin = pins[i];
      if (!pin.label) continue;
      const t = (elapsed / 3700 + 0.21 * i + 0.23) % 1;
      ctx.beginPath();
      ctx.arc(pin.x, pin.y, 10 + 20 * t, 0, tau);
      ctx.globalAlpha = 0.53 * (1 - t) * (1 - t);
      ctx.lineWidth = 1.25;
      ctx.strokeStyle = '#f54818';
      ctx.stroke();
    }
    ctx.restore();
  }
  function animate(time) {
    if (!lastTime || time - lastTime >= 40) {
      if (lastTime) elapsed += Math.min(64, time - lastTime);
      lastTime = time;
      if (drawingRoutes) {
        if (elapsed >= 640 + 58 * Math.max(0, arcs.length - 1)) drawingRoutes = false;
        paintBase();
      }
      if (tour && !flight) {
        if (!tour.restUntil) tour.restUntil = elapsed + 3300;
        if (elapsed >= tour.restUntil && !highlighted) visitStop();
      }
      if (!flight?.frame && !(preferStill && tour)) paint();
    }
    frame = requestAnimationFrame(animate);
  }
  function play() {
    cancelAnimationFrame(frame);
    lastTime = 0;
    if (paused && drawingRoutes) {
      drawingRoutes = false;
      paintBase();
      paint();
    }
    motion.dataset.paused = String(paused);
    motion.title = paused ? '播放地图动效' : '暂停地图动效';
    motion.setAttribute('aria-label', motion.title);
    if (!paused && visible && !document.hidden && !details.open) {
      frame = requestAnimationFrame(animate);
    } else endTour();
  }
  function resize() {
    width = world.getBoundingClientRect().width;
    if (!width) return;
    offset = width * 0.21;
    const actual = Math.min(1880, Math.round((width + 2 * offset) * Math.min(devicePixelRatio || 1, 2)));
    scale = actual / (width + 2 * offset);
    canvas.width = canvas.height = still.width = still.height = actual;
    lines.setTransform(scale, 0, 0, scale, scale * offset, scale * offset);
    layout();
  }
  motion.addEventListener('click', () => {
    paused = !paused;
    if (paused) stopFlight();
    play();
  });
  reduced.addEventListener?.('change', (event) => {
    preferStill = event.matches;
    paused = preferStill;
    play();
    syncCruise();
  });
  document.addEventListener('visibilitychange', play);
  new MutationObserver(play).observe(details, {
    attributes: true,
    attributeFilter: ['open'],
  });
  if ('IntersectionObserver' in window) {
    new IntersectionObserver(([entry]) => {
      visible = entry.isIntersecting;
      play();
    }).observe(world);
  }
  document.addEventListener('nodepool:ready', (event) => {
    regions = event.detail.filter((p) => Number.isFinite(p.lon)).sort((a, b) => b.count - a.count);
    if (!regions.length) return;
    for (const item of regions) {
      item.button = regionButton(item);
      select.add(new Option(item.name, item.code));
    }
    expand.hidden = !full.showModal;
    controls.hidden = false;
    drawingRoutes = !paused;
    syncCruise();
    resize();
    play();
  });
  window.addEventListener('resize', resize);
  document.addEventListener('nodepool:focus', (event) => {
    if (!full.open && full.showModal) openWorld();
    centerRegion(event.detail);
  });
  if ('ResizeObserver' in window) {
    const observer = new ResizeObserver(resize);
    observer.observe(world);
    observer.observe(world.parentElement);
  }
  document.fonts.ready.then(resize);
})();
