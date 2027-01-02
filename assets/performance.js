// Compare measurements from the current public snapshot, without running network tests here.
(() => {
  'use strict';
  const byId = (id) => document.getElementById(id);
  const canvas = byId('scatter');
  const ctx = canvas.getContext('2d');
  if (!ctx) return;
  const display = byId('pointStats');
  const quickest = byId('bestDelay');
  const fastest = byId('bestSpeed');
  const filter = byId('roundFloor');
  const reduced = matchMedia('(prefers-reduced-motion: reduce)');
  let scanning = false;
  let inView = false;
  let animationFrame = 0;
  let aim;
  let cursor;
  let allPoints = [];
  let points = [];
  let pinned = false;
  let topSpeed;
  let selected;
  let scales;
  let resize;

  function updateDetails() {
    const { region, type, suffix, delay, speed, samples } = selected;
    const prior = display.querySelectorAll('.round-bars i');
    const name = document.createElement('strong');
    name.textContent = region.name;
    const tag = document.createElement('span');
    tag.textContent = type.toUpperCase() + (suffix ? ' · ' + suffix : '');
    const values = document.createElement('dl');
    for (const [label, number, unit] of [
      ['延迟', delay, 'ms'],
      ['下载中位数', speed.toFixed(2), 'MB/s'],
    ]) {
      const group = document.createElement('div');
      const title = document.createElement('dt');
      const value = document.createElement('dd');
      const units = document.createElement('small');
      title.textContent = label;
      value.textContent = number;
      units.textContent = ' ' + unit;
      value.append(units);
      group.append(title, value);
      values.append(group);
    }
    display.replaceChildren(name, tag, values);
    if (samples.length) {
      const rounds = document.createElement('ol');
      rounds.className = 'round-bars';
      rounds.setAttribute('aria-label', '三轮下载速度');
      const peak = Math.max(...samples, 0.001);
      samples.forEach((value, i) => {
        const line = document.createElement('li');
        const track = document.createElement('i');
        const previous = prior[i]?.style.getPropertyValue('--amount');
        if (previous) track.style.setProperty('--previous', previous);
        track.style.setProperty('--amount', (100 * value) / peak + '%');
        line.append('第 ' + (i + 1) + ' 轮', track, value.toFixed(2) + ' MB/s');
        rounds.append(line);
      });
      display.append(rounds);
    }
    quickest.setAttribute('aria-pressed', String(selected === points[0]));
    fastest.setAttribute('aria-pressed', String(selected === topSpeed));
    byId('goRegion').textContent = '查看' + region.name + '线路 →';
  }

  function gridLine(x1, y1, x2, y2) {
    ctx.beginPath();
    ctx.moveTo(x1, y1);
    ctx.lineTo(x2, y2);
    ctx.stroke();
  }
  function animatePlot(time) {
    animationFrame = 0;
    draw(time);
  }
  function scan() {
    if (reduced.matches || !inView || !scales) return;
    scanning = performance.now();
    draw();
  }
  function draw(time = performance.now()) {
    const { width, height, maxDelay, minPower, maxPower } = scales;
    const left = 31,
      bottom = height - 24,
      right = width - 17,
      top = 14;
    const projectX = (delay) => left + (delay / maxDelay) * (right - left);
    const projectY = (speed) =>
      top + ((maxPower - Math.log2(speed)) / (maxPower - minPower)) * (bottom - top);
    ctx.clearRect(0, 0, width, height);
    ctx.fillStyle = '#b6bdb2';
    ctx.font = '11px Inter, system-ui, sans-serif';
    ctx.lineWidth = 1;
    ctx.strokeStyle = '#c6cdb62e';
    ctx.setLineDash([3, 4]);
    ctx.textAlign = 'right';
    ctx.textBaseline = 'middle';
    const step = Math.max(1, Math.ceil((maxPower - minPower) / 7));
    for (let p = minPower; p <= maxPower; p += step) {
      const y = projectY(2 ** p);
      ctx.fillText(String(2 ** p), left - 9, y);
      gridLine(left, y, right, y);
    }
    const ticks = width > 585 ? 6 : 4;
    ctx.textAlign = 'center';
    for (let n = 0; n <= ticks; n++) {
      const delay = Math.round((n * maxDelay) / ticks);
      const x = projectX(delay);
      ctx.fillText(String(delay), x, height - 8);
      gridLine(x, top, x, bottom);
    }
    for (const p of points) {
      p.x = projectX(p.delay);
      p.y = projectY(p.speed);
    }
    const { x, y } = selected;
    // Sweep over the published samples, never interpolate the measurements.
    // Only the guide lines travel when the selected route changes.
    let sweep = right + 20;
    if (scanning !== false) {
      const step = Math.max(0, (time - scanning) / 940);
      if (step >= 1 || reduced.matches) scanning = false;
      else {
        sweep = left + (right - left) * step;
        const edge = Math.min(80, (right - left) * 0.18);
        const ink = ctx.createLinearGradient(sweep - edge, 0, sweep, 0);
        ink.addColorStop(0, '#ff774800');
        ink.addColorStop(1, '#ff774837');
        ctx.fillStyle = ink;
        const start = Math.max(left, sweep - edge);
        ctx.fillRect(start, top, sweep - start, bottom - top);
        ctx.fillStyle = '#ff996d';
        ctx.fillRect(sweep, top, 1, bottom - top);
      }
    }
    cursor = { x, y };
    if (aim) {
      const step = Math.max(0, (time - aim.start) / 260);
      if (step >= 1 || reduced.matches) aim = null;
      else {
        const remaining = (1 - step) ** 3;
        cursor.x += (aim.x - x) * remaining;
        cursor.y += (aim.y - y) * remaining;
      }
    }
    ctx.strokeStyle = '#ffab80b3';
    gridLine(cursor.x, top, cursor.x, bottom);
    gridLine(left, cursor.y, right, cursor.y);
    ctx.setLineDash([]);
    for (const p of points) {
      if (p === selected) continue;
      const related = p.region === selected.region;
      const underScan = Math.abs(p.x - sweep) < 12;
      ctx.beginPath();
      ctx.arc(p.x, p.y, underScan ? 5.4 : related ? 4.4 : 3.9, 0, Math.PI * 2);
      ctx.fillStyle = underScan ? '#ffce8e' : related ? '#ff966a' : '#d6dbccd0';
      ctx.fill();
      ctx.strokeStyle = '#1e221f';
      ctx.stroke();
    }
    // Concentric rings distinguish the selection without relying on color alone.
    ctx.beginPath();
    ctx.arc(x, y, 10.5, 0, Math.PI * 2);
    ctx.fillStyle = '#1e221f';
    ctx.fill();
    ctx.beginPath();
    ctx.arc(x, y, 9.2, 0, Math.PI * 2);
    ctx.strokeStyle = '#ff9b72';
    ctx.lineWidth = 1.4;
    ctx.stroke();
    ctx.beginPath();
    ctx.arc(x, y, 5, 0, Math.PI * 2);
    ctx.fillStyle = '#ff7748';
    ctx.fill();
    if ((scanning !== false || aim) && !animationFrame) animationFrame = requestAnimationFrame(animatePlot);
  }
  function sizePlot() {
    const width = canvas.clientWidth,
      height = canvas.clientHeight;
    if (!width || !height || !points.length) return;
    const pixelRatio = Math.min(devicePixelRatio || 1, 2);
    canvas.width = Math.round(pixelRatio * width);
    canvas.height = Math.round(pixelRatio * height);
    ctx.setTransform(pixelRatio, 0, 0, pixelRatio, 0, 0);
    const slowest = points[points.length - 1].delay;
    const floor = Math.min(...points.map((p) => p.speed));
    const minPower = Math.floor(Math.log2(floor));
    const maxPower = Math.max(minPower + 1, Math.ceil(Math.log2(topSpeed.speed)));
    const slices = width > 585 ? 6 : 4;
    const unit = slowest >= 1500 ? 100 : 10;
    const maxDelay = Math.max(1, Math.ceil(slowest / (slices * unit))) * slices * unit;
    aim = null;
    scales = { width, height, minPower, maxPower, maxDelay };
    draw();
  }
  function select(point, pin = true) {
    if (!point) return;
    pinned = pin;
    if (point === selected) return;
    scanning = false;
    aim = pin && cursor && !reduced.matches ? { ...cursor, start: performance.now() } : null;
    selected = point;
    updateDetails();
    draw();
  }
  function selectNearest(event) {
    if (!points.length) return;
    const rect = canvas.getBoundingClientRect();
    let nearest,
      distance = event.pointerType === 'touch' ? 40 : 24;
    for (const point of points) {
      const d = Math.hypot(event.clientX - rect.left - point.x, event.clientY - rect.top - point.y);
      if (d < distance) {
        distance = d;
        nearest = point;
      }
    }
    select(nearest, event.type === 'click');
  }
  function openRegion() {
    document.dispatchEvent(
      new CustomEvent('nodepool:region', { detail: { code: selected.region.code, row: selected.row } })
    );
  }
  canvas.addEventListener('pointermove', (event) => {
    if (!pinned && event.pointerType !== 'touch') selectNearest(event);
  });
  canvas.addEventListener('pointerleave', () => {
    pinned = false;
  });
  canvas.addEventListener('click', selectNearest);
  canvas.addEventListener('keydown', (event) => {
    if (event.key === 'Enter') {
      event.preventDefault();
      openRegion();
      return;
    }
    if (!['ArrowLeft', 'ArrowRight', 'Home', 'End'].includes(event.key)) return;
    event.preventDefault();
    let next = points.indexOf(selected) + (event.key === 'ArrowLeft' ? -1 : 1);
    if (event.key === 'Home') next = 0;
    if (event.key === 'End') next = points.length - 1;
    select(points[(next + points.length) % points.length]);
  });
  quickest.addEventListener('click', () => select(points[0]));
  fastest.addEventListener('click', () => select(topSpeed));
  byId('goRegion').addEventListener('click', openRegion);

  function filterPoints() {
    const floor = Number(filter?.value) || 0;
    points = floor ? allPoints.filter((p) => p.minimum >= floor) : allPoints;
    if (!points.length) {
      filter.value = '0';
      points = allPoints;
    }
    pinned = false;
    selected = points[0];
    topSpeed = points.reduce((top, row) => (row.speed > top.speed ? row : top));
    const total =
      points.length === allPoints.length ? '共 ' + points.length : points.length + ' / ' + allPoints.length;
    byId('pointInfo').textContent = total + ' 个实测点 · 点按查看';
    updateDetails();
    sizePlot();
  }
  filter?.addEventListener('change', () => {
    filterPoints();
    scan();
  });
  document.addEventListener(
    'nodepool:measured',
    (event) => {
      allPoints = event.detail
        .flatMap((region) =>
          region.rows.map((row) => ({
            ...row,
            region,
            row,
            minimum: row.samples.length === 3 ? Math.min(...row.samples) : null,
          }))
        )
        .sort((a, b) => a.delay - b.delay || b.speed - a.speed);
      if (!allPoints.length) return;
      if (filter) {
        const bestFloor = Math.max(...allPoints.map((point) => point.minimum));
        for (const option of filter.options) option.disabled = Number(option.value) > bestFloor;
        byId('speedFilter').hidden = bestFloor < 0.5;
      }
      byId('performance').hidden = false;
      filterPoints();
      if ('IntersectionObserver' in window) {
        let firstView = true;
        const observer = new IntersectionObserver(
          ([entry]) => {
            inView = entry.isIntersecting;
            if (!inView) {
              aim = null;
              scanning = false;
            } else if (firstView) {
              firstView = false;
              scan();
            }
          },
          { threshold: 0.35 }
        );
        observer.observe(canvas);
      } else inView = true;
      if ('ResizeObserver' in window) {
        resize = new ResizeObserver(sizePlot);
        resize.observe(canvas);
      } else {
        window.addEventListener('resize', sizePlot);
      }
    },
    { once: true }
  );
})();
