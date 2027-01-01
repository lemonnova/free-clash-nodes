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
  let allPoints = [];
  let points = [];
  let pinned = false;
  let topSpeed;
  let selected;
  let scales;
  let resize;

  function updateDetails() {
    const { region, type, suffix, delay, speed, samples } = selected;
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
  function draw() {
    const { width, height, maxDelay, minPower, maxPower } = scales;
    const left = 31,
      bottom = height - 24,
      right = width - 17,
      top = 14;
    const projectX = (delay) => left + (delay / maxDelay) * (right - left);
    const projectY = (speed) =>
      top + ((maxPower - Math.log2(speed)) / (maxPower - minPower)) * (bottom - top);
    ctx.clearRect(0, 0, width, height);
    ctx.fillStyle = '#91a7c4';
    ctx.font = '11px Inter, system-ui, sans-serif';
    ctx.lineWidth = 1;
    ctx.strokeStyle = '#8cb7f31f';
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
    ctx.strokeStyle = '#5bdcff80';
    gridLine(x, top, x, bottom);
    gridLine(left, y, right, y);
    ctx.setLineDash([]);
    for (const p of points) {
      if (p === selected) continue;
      const related = p.region === selected.region;
      ctx.beginPath();
      ctx.arc(p.x, p.y, related ? 4.4 : 3.9, 0, Math.PI * 2);
      ctx.fillStyle = related ? '#54dcd9' : '#539cffcb';
      ctx.fill();
      ctx.strokeStyle = '#0e203a';
      ctx.stroke();
    }
    const glow = ctx.createRadialGradient(x, y, 1, x, y, 21);
    glow.addColorStop(0, '#49ebffd9');
    glow.addColorStop(1, '#3ad4ff00');
    ctx.fillStyle = glow;
    ctx.fillRect(x - 21, y - 21, 42, 42);
    ctx.beginPath();
    ctx.arc(x, y, 9.2, 0, Math.PI * 2);
    ctx.strokeStyle = '#88f2ff';
    ctx.lineWidth = 1.4;
    ctx.stroke();
    ctx.beginPath();
    ctx.arc(x, y, 5, 0, Math.PI * 2);
    ctx.fillStyle = 'white';
    ctx.fill();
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
    scales = { width, height, minPower, maxPower, maxDelay };
    draw();
  }
  function select(point, pin = true) {
    if (!point) return;
    pinned = pin;
    if (point === selected) return;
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
  filter?.addEventListener('change', filterPoints);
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
