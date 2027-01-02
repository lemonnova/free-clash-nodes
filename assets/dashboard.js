(() => {
  const byId = (id) => document.getElementById(id);
  const palette = byId('palette');
  const root = document.documentElement;
  const tint = document.querySelector('meta[name="theme-color"]');
  const reduced = matchMedia('(prefers-reduced-motion: reduce)');
  const settle = 'cubic-bezier(.21,.77,.2,1)';
  // Each reveal is progressive enhancement; links remain visible before JS and
  // in browsers without IntersectionObserver or Web Animations.
  function whenSeen(elements, reveal) {
    if (reduced.matches || !window.IntersectionObserver || !Element.prototype.animate) return;
    const observer = new IntersectionObserver((entries) => {
      for (const entry of entries) {
        if (!entry.isIntersecting) continue;
        observer.unobserve(entry.target);
        if (!reduced.matches) reveal(entry.target);
      }
    });
    for (const element of elements) observer.observe(element);
  }
  whenSeen(document.querySelectorAll('.section .heading h2'), (title) => {
    title.animate(
      [{ clipPath: 'inset(0 0 64% 0)', transform: 'translateY(9px)' }, { clipPath: 'inset(0)' }],
      { duration: 440, easing: settle }
    );
  });
  function syncPalette() {
    const night = root.dataset.theme === 'ink';
    palette.title = night ? '切换到日间配色' : '切换到夜间配色';
    palette.setAttribute('aria-label', palette.title);
    tint.content = getComputedStyle(root).getPropertyValue('--bg').trim();
  }
  if (palette) {
    syncPalette();
    palette.hidden = false;
    let transition;
    function switchPalette() {
      const night = root.dataset.theme !== 'ink';
      if (night) root.dataset.theme = 'ink';
      else delete root.dataset.theme;
      syncPalette();
      document.dispatchEvent(new Event('nodepool:palette'));
      try {
        if (night) localStorage.setItem('nodepool-theme', 'ink');
        else localStorage.removeItem('nodepool-theme');
      } catch {
        // Switching colors still works for the open page.
      }
    }
    palette.addEventListener('click', () => {
      transition?.skipTransition();
      if (reduced.matches || !document.startViewTransition) return switchPalette();
      const button = palette.getBoundingClientRect();
      const x = button.left + button.width / 2;
      const y = button.top + button.height / 2;
      const radius = Math.hypot(Math.max(x, innerWidth - x), Math.max(y, innerHeight - y));
      root.style.setProperty('--iris-center', x + 'px ' + y + 'px');
      root.style.setProperty('--iris-radius', Math.ceil(radius) + 'px');
      transition = document.startViewTransition(switchPalette);
      // A second click or a background tab can skip the visual transition.
      transition.ready.catch(() => {});
    });
    reduced.addEventListener?.('change', () => transition?.skipTransition());
  }
  const num = (value) =>
    value != null && Number.isFinite(Number(value))
      ? new Intl.NumberFormat('zh-CN').format(Number(value))
      : '—';
  const dateText = (value) => {
    if (!value) return null;
    const date = new Date(value);
    if (!Number.isFinite(date.getTime())) return null;
    const parts = new Intl.DateTimeFormat('zh-CN', {
      timeZone: 'Asia/Shanghai',
      year: 'numeric',
      month: '2-digit',
      day: '2-digit',
      hour: '2-digit',
      minute: '2-digit',
      hourCycle: 'h23',
    }).formatToParts(date);
    const p = {};
    parts.forEach((item) => {
      p[item.type] = item.value;
    });
    return p.year + '-' + p.month + '-' + p.day + ' ' + p.hour + ':' + p.minute;
  };
  const setBadge = (text, type) => {
    const badge = byId('statusBadge');
    badge.textContent = text;
    byId('updateMark').textContent = type ? text : '检测完成';
    const label = byId('updateMark').parentElement;
    if (type) label.dataset.status = type;
    else delete label.dataset.status;
    badge.className = 'status-badge ' + (type || '');
  };
  const setMetric = (id, value, suffix) => {
    const element = byId(id);
    element.textContent = '';
    element.append(document.createTextNode(num(value)));
    const unit = document.createElement('span');
    unit.textContent = suffix;
    element.append(unit);
    if (element.closest('.telemetry')) element.classList.add('measured');
  };

  const addressSources = document.querySelectorAll('.address-source');
  const rawRoot = 'https://raw.githubusercontent.com/lemonnova/free-clash-nodes/main/';
  const pagesRoot = 'https://lemonnova.github.io/free-clash-nodes/';
  const sources = {
    pages: { root: pagesRoot, name: 'GitHub Pages', qrSuffix: '' },
    raw: { root: rawRoot, name: 'GitHub Raw', qrSuffix: '-raw' },
    relay: {
      root: 'https://gh-proxy.com/' + rawRoot,
      name: 'gh-proxy.com',
      qrSuffix: '-relay',
      thirdParty: true,
    },
    backup: {
      root: 'https://ghproxy.net/' + rawRoot,
      name: 'ghproxy.net',
      qrSuffix: '-backup',
      thirdParty: true,
    },
  };
  const subscriptions = [...document.querySelectorAll('.sub-item')].map((row) => {
    const open = row.querySelector('a[href^="https://"]');
    const app = row.querySelector('.app-import');
    const copy = row.querySelector('[data-copy]');
    const address = row.querySelector('.sub-url');
    const name = row.querySelector('.sub-name').textContent;
    const path = copy.dataset.copy.startsWith(pagesRoot) ? copy.dataset.copy.slice(pagesRoot.length) : null;
    open.setAttribute('aria-label', '打开' + name + '地址');
    copy.setAttribute('aria-label', '复制' + name + '地址');
    if (app) app.setAttribute('aria-label', '在 Shadowrocket 中导入' + name);
    return { row, open, copy, path, app, address };
  });
  const qr = byId('rocketQR');
  const qrImage = qr.querySelector('img');
  let hasRocketNodes = false;
  function updateQRVisibility() {
    qr.hidden = !hasRocketNodes || !qrImage.complete || !qrImage.naturalWidth;
  }
  qrImage.addEventListener('load', updateQRVisibility);
  qrImage.addEventListener('error', updateQRVisibility);

  const confirmations = new WeakMap();
  function clearConfirmation(button) {
    clearTimeout(confirmations.get(button));
    button.classList.remove('copied');
  }
  function selectAddress(value, changed = false) {
    const source = sources[value];
    for (const group of addressSources) {
      group.querySelector('input[value="' + value + '"]').checked = true;
      const help = byId(group.getAttribute('aria-describedby'));
      help.textContent = source.thirdParty
        ? source.name +
          ' 是第三方转发服务，能看到下载请求和来源 IP。遇到 429（限流）或仍下载到旧版，请切回 GitHub Pages 或换一个来源，复制新地址替换原订阅地址。浏览器能下载但客户端超时？若客户端支持，可只为这条公开订阅选择直连更新。'
        : '更新超时可切换下载源，再复制新链接。后两项由第三方转发。';
      help.hidden = false;
    }
    for (const { open, copy, path, app, address } of subscriptions) {
      if (!path) continue;
      clearConfirmation(copy);
      const url = source.root + path;
      open.href = url;
      copy.dataset.copy = url;
      address.textContent = url;
      if (changed && !reduced.matches && address.offsetWidth) {
        address.animate?.([{ backgroundColor: 'var(--selected)' }, { backgroundColor: 'var(--soft)' }], {
          duration: 620,
          easing: 'ease-out',
        });
      }
      if (app) {
        app.href = path.endsWith('.conf')
          ? 'shadowrocket://config/add/' + url
          : 'shadowrocket://add/sub://' + btoa(url);
      }
    }
    const image = './docs/images/shadowrocket' + source.qrSuffix + '.png';
    qr.href = image;
    if (qrImage.getAttribute('src') !== image) qrImage.src = image;
    qr.querySelector('span').textContent = source.name + ' · 节点订阅';
    updateQRVisibility();
  }
  for (const group of addressSources) {
    group.addEventListener('change', (event) => selectAddress(event.target.value, true));
    group.hidden = false;
  }
  selectAddress(byId('addressSource').querySelector('input:checked').value);

  function showRegionChoices(counts, ordinary, data) {
    const entries = Object.entries(counts || {});
    const valid = entries.every(
      ([name, n]) => /^(?:[\u3400-\u9fff]{2,12}|[A-Z]{2})$/.test(name) && Number.isSafeInteger(n) && n > 0
    );
    if (!entries.length || !valid || entries.reduce((total, [, n]) => total + n, 0) !== ordinary) return;

    const multiple = entries.filter(([, n]) => n > 1).sort((a, b) => b[1] - a[1]);
    const single = entries.filter(([, n]) => n === 1);
    const choices = byId('regionChoices');
    const summary = choices.querySelector('summary');
    summary.textContent = num(entries.length) + ' 个地区中，' + num(multiple.length) + ' 个有同区备选';
    if (!multiple.length) summary.textContent = '本轮每个地区仅有 1 条线路';
    if (!single.length) summary.textContent = num(entries.length) + ' 个地区均有同区备选';
    if (multiple.length) {
      byId('multipleRoutes').textContent = multiple
        .map(([name, n]) => name + ' ' + num(n) + ' 条')
        .join('、');
      byId('multipleRoutes').hidden = false;
    }
    if (single.length) {
      byId('singleRoutes').textContent =
        '仅 1 条的地区有' + single.map(([name]) => name).join('、') + '。线路失效时，请手动换区。';
      byId('singleRoutes').hidden = false;
    }
    choices.hidden = false;
    showNetwork(entries, data);
  }

  function showOutcomes(check) {
    if (!check.checked) return;
    const missed = check.checked - check.passed;
    const counts = check.failure_counts || {};
    const labels = {
      challenge: '验证页',
      consent: '同意页',
      redirect: 'HTTP 跳转',
      tls: 'TLS 失败',
      timeout: '超时',
      homepage: '首页异常',
      other: '其他',
    };
    const entries = Object.entries(counts);
    const complete =
      entries.every(
        ([k, n]) => Object.prototype.hasOwnProperty.call(labels, k) && Number.isSafeInteger(n) && n > 0
      ) && entries.reduce((sum, [, n]) => sum + n, 0) === missed;
    const items = [['passed', '通过', check.passed]];
    if (complete) {
      for (const [key, label] of Object.entries(labels)) items.push([key, label, counts[key]]);
    } else {
      items.push(['miss', '未通过', missed]);
    }
    const bar = byId('checkBar');
    const key = byId('checkKey');
    bar.hidden = key.hidden = false;
    for (const [kind, label, count] of items) {
      if (!count) continue;
      const part = document.createElement('span');
      part.className = kind === 'other' ? 'miss' : kind;
      part.style.flexGrow = count;
      bar.append(part);
      const caption = document.createElement('span');
      caption.style.setProperty('--key', getComputedStyle(part).backgroundColor);
      caption.textContent = label + ' ' + num(count);
      key.append(caption);
    }
  }

  // Wait until both the document and the deferred globe script are ready.
  const snapshot = fetch('./status.json', { cache: 'no-store' }).catch(() => null);
  const ready =
    document.readyState === 'loading'
      ? new Promise((resolve) => document.addEventListener('DOMContentLoaded', resolve, { once: true }))
      : Promise.resolve();
  ready
    .then(() => snapshot)
    .then((response) => {
      if (!response?.ok) throw new Error('状态文件暂不可用');
      return response.json();
    })
    .then((data) => {
      const recheck = data.google_recheck;
      const twoRounds = recheck?.rounds === 2;
      const formatted = dateText(recheck?.finished_at);
      const reportTime = recheck?.finished_at || data.finished_at || data.last_success || data.generated_at;
      const hasPassed = Number.isSafeInteger(recheck?.passed) && recheck.passed >= 0;
      const hasCounts =
        hasPassed && Number.isSafeInteger(recheck.checked) && recheck.checked >= recheck.passed;
      byId('statusCardTitle').textContent = twoRounds
        ? 'Google 晚间两轮复核'
        : hasPassed
          ? '普通节点 Google 复核'
          : '普通节点完整测速';
      const through = twoRounds ? '两轮通过 ' : '通过 ';
      const checked = hasCounts ? ' / ' + num(recheck.checked) : '';
      const speedTime = dateText(data.finished_at);
      byId('statusDate').textContent = hasPassed
        ? through + num(recheck.passed) + checked + ' 条'
        : speedTime
          ? '完整测速通过 ' + num(data.quality?.final_count) + ' 条'
          : '暂无复核结果';
      byId('statusTime').textContent = formatted
        ? '复核完成 · ' + formatted
        : speedTime
          ? '测速完成 · ' + speedTime
          : '检测时间暂缺';
      if (hasCounts) showOutcomes(recheck);

      const evening = twoRounds ? recheck : recheck?.evening_pool;
      const eveningTime = dateText(evening?.finished_at);
      if (eveningTime && Number.isSafeInteger(evening.passed) && evening.passed >= 0) {
        const summary = '晚间两轮通过 ' + num(evening.passed) + ' 条';
        if (!twoRounds) {
          byId('eveningDate').textContent = summary + ' · ' + eveningTime;
          byId('eveningDate').hidden = false;
        }
        const last = byId('eveningResult');
        last.textContent = eveningTime + ' ' + summary + '。';
        if (!twoRounds && formatted && hasCounts && recheck.checked === evening.passed) {
          last.textContent += formatted + ' 再测，其中 ' + num(recheck.passed) + ' 条通过。';
        }
        const { previous_passed: previous, retained, recovered } = recheck;
        if (
          [previous, retained, recovered].every((n) => Number.isSafeInteger(n) && n >= 0) &&
          previous > 0 &&
          retained <= previous &&
          retained + recovered === recheck.passed
        ) {
          last.textContent +=
            '上一版 ' +
            num(previous) +
            ' 条中保留 ' +
            num(retained) +
            ' 条' +
            (recovered ? '，另有 ' + num(recovered) + ' 条恢复可用。' : '。');
        }
        last.hidden = false;
      }

      if (hasPassed && speedTime && data.measurement_status !== 'failed' && data.status !== 'failed') {
        byId('speedDate').textContent = '三轮下载测速完成 · ' + speedTime;
        byId('speedDate').hidden = false;
      }
      const gemini = data.gemini || {};
      const stamp = /^(\d{4})(\d{2})(\d{2})-(\d{2})(\d{2})\d{2}$/.exec(gemini.stamp);
      const manual = gemini.api === 0 || gemini.policy === 'manual';
      if (manual || stamp) {
        const details = [manual ? 'Gemini 跟随手动选择' : 'Gemini'];
        if (!manual && Number.isSafeInteger(gemini.api) && gemini.api > 0) {
          details.push('首选 ' + num(gemini.api) + ' 条');
        }
        if (Number.isSafeInteger(gemini.backup) && gemini.backup > 0) {
          details.push('手选备用 ' + num(gemini.backup) + ' 条');
        }
        if (stamp) {
          details.push(
            '专项批次 ' + stamp[1] + '-' + stamp[2] + '-' + stamp[3] + ' ' + stamp[4] + ':' + stamp[5]
          );
        }
        byId('geminiDate').textContent = details.join(' · ');
        byId('geminiDate').hidden = false;
      }

      if (data.status === 'measured' && data.measurement_status === 'completed') {
        setBadge('检测已完成', '');
      } else if (data.status === 'failed' || data.measurement_status === 'failed') {
        setBadge('本轮未完成', 'error');
      } else {
        setBadge('查看报告状态', 'warn');
      }

      const artifacts = data.artifacts || {};
      const rocket = data.shadowrocket || {};
      hasRocketNodes = Number.isSafeInteger(rocket.nodes) && rocket.nodes > 0;
      if (rocket.nodes === 0 && rocket.rules > 0) {
        byId('rocketGuide').textContent = '本轮暂无小火箭兼容线路。已有节点可单独导入下方 .conf 分流配置。';
      }
      updateQRVisibility();
      for (const { row, path, address } of subscriptions) {
        let count = artifacts[path]?.count;
        if (path === 'sub/shadowrocket.yaml') count = rocket.nodes;
        if (path === 'sub/shadowrocket.b64') count = rocket.base64;
        if (path === 'sub/shadowrocket.conf') count = rocket.rules;
        if (path === 'sub/auto.yaml') {
          count = count ?? gemini.total ?? artifacts['clash.yaml']?.count;
          const auto = data.auto_selection;
          if (
            Number.isInteger(auto?.candidates) &&
            auto.candidates > 0 &&
            auto.candidates <= Math.min(36, count) &&
            Number.isInteger(auto.regions) &&
            auto.regions > 0 &&
            auto.regions <= auto.candidates &&
            Number.isInteger(auto.returning) &&
            auto.returning >= 0 &&
            auto.returning <= auto.candidates
          ) {
            const description = row.querySelector('.sub-desc');
            description.textContent =
              num(auto.regions) +
              ' 个地区的 ' +
              num(auto.candidates) +
              ' 条自动候选中，' +
              num(auto.returning) +
              ' 条连续入选且三轮达标';
            if (
              Number.isInteger(auto.entry_groups) &&
              auto.entry_groups > 0 &&
              auto.entry_groups <= auto.candidates
            ) {
              description.textContent += ' · ' + num(auto.entry_groups) + ' 组入口';
            }
          }
        }
        if (path === 'sub/v2rayn.b64') count = data.v2rayn_exported;
        if (count === 0) {
          if (path === 'sub/shadowrocket.b64') {
            row.hidden = true;
            continue;
          }
          row.querySelector('.sub-desc').hidden = true;
          row.querySelector('.sub-actions').hidden = true;
          address.hidden = true;
          const unavailable = document.createElement('span');
          unavailable.className = 'sub-empty';
          unavailable.textContent = path.endsWith('.conf') ? '本轮暂无分流规则' : '本轮暂无合格线路';
          row.append(unavailable);
        } else if (Number.isInteger(count) && count > 0) {
          row
            .querySelector('.sub-desc')
            .prepend(num(count) + (path.endsWith('.conf') ? ' 条规则 · ' : ' 条 · '));
        }
      }
      const stats = data.stats || {};
      const quality = data.quality || {};
      const ordinary = quality.final_count ?? artifacts['sub/nodes.yaml']?.count;
      if (artifacts['clash.yaml']?.count > 0) showRegionChoices(data.ordinary_region_counts, ordinary, data);
      setMetric('metricNodes', gemini.total ?? artifacts['clash.yaml']?.count ?? ordinary, '条');
      setMetric(
        'metricGemini',
        Number.isSafeInteger(gemini.api) && gemini.api >= 0 ? gemini.api : null,
        '条'
      );
      const added = Number.isSafeInteger(gemini.extra) && gemini.extra > 0 ? gemini.extra : 0;
      byId('metricDetail').textContent =
        '普通 ' + num(ordinary) + (added ? ' · Gemini 新增 ' + num(added) : '');
      const http = data.ordinary_http_count;
      if (Number.isSafeInteger(http) && http > 0 && http <= ordinary) {
        byId('protocolNote').textContent =
          '普通线路中有 ' +
          num(http) +
          ' 条 HTTP 代理，只支持 TCP。网页可用时，语音或游戏仍需单独确认 UDP 支持。';
        byId('protocolNote').hidden = false;
      }
      if (hasPassed) {
        byId('metricGoogle').previousElementSibling.textContent = 'Google 复核';
        setMetric('metricGoogle', recheck.passed, checked || '个');
        const first =
          twoRounds && Number.isSafeInteger(recheck.first_passed)
            ? '首轮通过 ' + num(recheck.first_passed) + ' 条，'
            : '';
        byId('googleDetail').textContent = twoRounds
          ? first + '两轮通过 ' + num(recheck.passed) + ' 条'
          : hasCounts
            ? '复核受测 ' +
              num(recheck.checked) +
              ' 条，未通过 ' +
              num(recheck.checked - recheck.passed) +
              ' 条'
            : '本次复核通过';
      } else {
        setMetric('metricGoogle', quality.google_pass, '个');
        byId('googleDetail').textContent = '完整检测时通过 Google 检查';
      }
      setMetric('metricFast', artifacts['sub/asia-fast.yaml'] && artifacts['sub/asia-fast.yaml'].count, '个');
      setMetric('metricSources', stats.sources_live, ' / ' + num(stats.sources_total));

      const at = dateText(reportTime);
      if (at) {
        const time = byId('updateTime');
        time.textContent = at.slice(5) + (hasPassed ? ' 复核' : ' 测速') + ' · 北京时间';
        time.hidden = false;
      }
      const ageHours = reportTime ? (Date.now() - new Date(reportTime).getTime()) / 36e5 : NaN;
      if (
        data.status === 'measured' &&
        data.measurement_status === 'completed' &&
        Number.isFinite(ageHours) &&
        ageHours > 36
      ) {
        setBadge('报告时间较早', 'warn');
      }
    })
    .catch(() => {
      byId('statusDate').textContent = '状态暂不可读取';
      byId('statusTime').textContent = '可直接打开 status.json 查看最近一次公开记录';
      setBadge('状态待查看', 'warn');
      byId('regionEmpty').firstChild.textContent = '地区数据暂时不可读取，请查看';
    });

  // Links, keyboard navigation and the details dialog also work on touch screens.
  const nav = byId('siteNav');
  const compact = matchMedia('(max-width: 780px)');
  const extraLinks = byId('extraLinks');
  extraLinks.open = !compact.matches;
  compact.addEventListener?.('change', (event) => {
    extraLinks.open = !event.matches;
  });
  const menuButton = byId('toggleNav');
  function toggleNav(open) {
    nav.classList.toggle('is-open', open);
    menuButton.setAttribute('aria-expanded', String(open));
    menuButton.setAttribute('aria-label', open ? '收起导航' : '展开导航');
  }
  menuButton.addEventListener('click', () => toggleNav(!nav.classList.contains('is-open')));
  document.addEventListener('click', (event) => {
    if (!menuButton.contains(event.target)) toggleNav(false);
  });
  document.addEventListener('keydown', (event) => {
    if (event.key === 'Escape' && nav.classList.contains('is-open')) {
      toggleNav(false);
      menuButton.focus();
    }
  });
  document.addEventListener('focusin', (event) => {
    if (!event.target.closest('.topbar')) toggleNav(false);
  });
  const navLinks = Array.from(nav.querySelectorAll('a'));
  const sections = navLinks.map((link) => document.querySelector(link.hash));
  let navFrame = 0;
  function syncNav(remeasure = false) {
    navFrame = 0;
    let current = 0;
    sections.forEach((section, index) => {
      if (section.getBoundingClientRect().top < 136) current = index;
    });
    const link = navLinks[current];
    if (remeasure !== true && link.hasAttribute('aria-current')) return;
    if (!compact.matches) {
      nav.style.setProperty('--tab-x', link.offsetLeft + 'px');
      nav.style.setProperty('--tab-width', link.offsetWidth + 'px');
    }
    navLinks.forEach((item, index) => {
      if (index === current) item.setAttribute('aria-current', 'page');
      else item.removeAttribute('aria-current');
    });
  }
  window.addEventListener(
    'scroll',
    () => {
      if (!navFrame) navFrame = requestAnimationFrame(syncNav);
    },
    { passive: true }
  );
  window.addEventListener('resize', () => {
    if (innerWidth > 780) toggleNav(false);
    syncNav(true);
  });
  syncNav(true);
  document.fonts?.ready.then(() => syncNav(true));

  const dialog = byId('detailsDialog');
  const dialogBody = byId('dialogBody');
  function element(tag, text, className) {
    const value = document.createElement(tag);
    if (text != null) value.textContent = text;
    if (className) value.className = className;
    return value;
  }
  function openDialog(title, contents) {
    byId('dialogTitle').textContent = title;
    dialogBody.replaceChildren(...contents);
    if (dialog.showModal) dialog.showModal();
    else dialog.setAttribute('open', '');
    dialog.scrollTop = 0;
  }
  if (!dialog.close)
    dialog.close = () => {
      dialog.removeAttribute('open');
      dialog.dispatchEvent(new Event('close'));
    };
  byId('closeDialog').addEventListener('click', () => dialog.close());
  dialog.addEventListener('click', (event) => {
    if (event.target !== dialog) return;
    const rect = dialog.getBoundingClientRect();
    if (
      event.clientX < rect.left ||
      event.clientX > rect.right ||
      event.clientY < rect.top ||
      event.clientY > rect.bottom
    )
      dialog.close();
  });
  dialog.addEventListener('close', () => {
    const toast = byId('toast');
    toast.classList.remove('show');
    document.body.append(toast);
  });

  // The QR sheet is generated and decoded at build time for these fixed public URLs.
  const qrParts = [
    'sub/auto.yaml',
    'clash.yaml',
    'sub/v2rayn.b64',
    'sub/nodes.yaml',
    'sub/asia.yaml',
    'sub/asia-fast.yaml',
    'sub/shadowrocket.yaml',
    'sub/shadowrocket.conf',
    'sub/shadowrocket.b64',
  ];
  const qrRoots = ['pages', 'raw', 'relay', 'backup'].map((key) => sources[key].root);
  let qrSheet;
  function qrDialog(subscription) {
    const link = subscription.copy.dataset.copy;
    const part = qrParts.indexOf(subscription.path);
    const prefix = qrRoots.findIndex((root) => root + subscription.path === link);
    if (part < 0 || prefix < 0) return;
    const index = prefix * qrParts.length + part;
    const address = element('code', link, 'sub-url');
    const hint = element('p', '正在载入二维码…', 'note');
    const copy = element('button', '复制链接', 'button primary');
    copy.addEventListener('click', () => copyAddress(link, copy));
    openDialog(subscription.row.querySelector('.sub-name').textContent, [hint, address, copy]);
    if (!qrSheet) {
      qrSheet = new Image();
      qrSheet.src = './assets/qr-grid.png';
    }
    qrSheet
      .decode()
      .then(() => {
        if (!hint.isConnected || !dialog.open) return;
        const side = qrSheet.naturalWidth / 6;
        const picture = element('canvas', null, 'qr');
        picture.width = picture.height = side * 6;
        picture.setAttribute('role', 'img');
        picture.setAttribute('aria-label', '当前订阅地址二维码');
        const ctx = picture.getContext('2d');
        ctx.imageSmoothingEnabled = false;
        ctx.drawImage(
          qrSheet,
          (index % 6) * side,
          Math.floor(index / 6) * side,
          side,
          side,
          0,
          0,
          picture.width,
          picture.height
        );
        hint.before(picture);
        hint.textContent = '用支持订阅扫码的客户端扫描，或复制下方链接。';
      })
      .catch(() => {
        hint.textContent = '二维码暂时不可用，请复制链接。';
        qrSheet = null;
      });
  }
  for (const option of subscriptions) {
    const toggle = option.row.querySelector('.show-qr');
    if (!toggle || !dialog.showModal || !HTMLImageElement.prototype.decode) continue;
    const label = option.row.querySelector('.sub-name').textContent + '二维码';
    toggle.setAttribute('aria-label', label);
    toggle.title = label;
    toggle.hidden = false;
    toggle.addEventListener('click', () => qrDialog(option));
  }

  // Positions are illustrative regional centers, never the locations of individual machines.
  const centers = new Map(
    [
      ['香港', 'HK', 114.16, 22.3],
      ['日本', 'JP', 139.75, 35.7],
      ['新加坡', 'SG', 103.82, 1.35],
      ['韩国', 'KR', 126.98, 37.57],
      ['台湾', 'TW', 121.56, 25.05],
      ['澳门', 'MO', 113.55, 22.2],
      ['美国', 'US', -121.9, 37.33],
      ['加拿大', 'CA', -123.12, 49.28],
      ['英国', 'GB', -0.13, 51.51],
      ['德国', 'DE', 8.68, 50.11],
      ['法国', 'FR', 2.35, 48.86],
      ['荷兰', 'NL', 4.9, 52.37],
      ['俄罗斯', 'RU', 37.62, 55.75],
      ['泰国', 'TH', 100.5, 13.75],
      ['越南', 'VN', 106.66, 10.82],
      ['马来西亚', 'MY', 101.69, 3.14],
      ['印尼', 'ID', 106.85, -6.2],
      ['菲律宾', 'PH', 120.98, 14.6],
      ['印度', 'IN', 72.88, 19.08],
      ['澳大利亚', 'AU', 151.21, -33.87],
      ['克罗地亚', 'HR', 15.98, 45.81],
      ['波兰', 'PL', 21.01, 52.23],
      ['瑞典', 'SE', 18.07, 59.33],
      ['芬兰', 'FI', 24.94, 60.17],
      ['挪威', 'NO', 10.75, 59.91],
      ['瑞士', 'CH', 8.54, 47.38],
      ['奥地利', 'AT', 16.37, 48.21],
      ['意大利', 'IT', 9.19, 45.46],
      ['西班牙', 'ES', -3.7, 40.42],
      ['葡萄牙', 'PT', -9.14, 38.72],
      ['爱尔兰', 'IE', -6.26, 53.35],
      ['比利时', 'BE', 4.35, 50.85],
      ['丹麦', 'DK', 12.57, 55.68],
      ['捷克', 'CZ', 14.42, 50.08],
      ['罗马尼亚', 'RO', 26.1, 44.43],
      ['乌克兰', 'UA', 30.52, 50.45],
      ['白俄罗斯', 'BY', 27.56, 53.9],
      ['土耳其', 'TR', 28.98, 41.01],
      ['阿联酋', 'AE', 55.27, 25.2],
      ['以色列', 'IL', 34.78, 32.08],
      ['巴西', 'BR', -46.63, -23.55],
      ['阿根廷', 'AR', -58.38, -34.6],
      ['智利', 'CL', -70.67, -33.45],
      ['墨西哥', 'MX', -99.13, 19.43],
      ['南非', 'ZA', 28.05, -26.2],
      ['哈萨克斯坦', 'KZ', 76.89, 43.24],
      ['摩尔多瓦', 'MD', 28.83, 47.01],
      ['立陶宛', 'LT', 25.28, 54.69],
      ['拉脱维亚', 'LV', 24.11, 56.95],
      ['爱沙尼亚', 'EE', 24.75, 59.44],
      ['保加利亚', 'BG', 23.32, 42.7],
      ['匈牙利', 'HU', 19.04, 47.5],
      ['希腊', 'GR', 23.73, 37.98],
      ['塞尔维亚', 'RS', 20.46, 44.82],
      ['斯洛伐克', 'SK', 17.11, 48.15],
      ['斯洛文尼亚', 'SI', 14.5, 46.06],
      ['卢森堡', 'LU', 6.13, 49.61],
      ['冰岛', 'IS', -21.95, 64.15],
      ['新西兰', 'NZ', 174.76, -36.85],
      ['巴基斯坦', 'PK', 67.01, 24.87],
      ['孟加拉', 'BD', 90.4, 23.81],
      ['斯里兰卡', 'LK', 79.86, 6.93],
      ['尼泊尔', 'NP', 85.32, 27.72],
      ['柬埔寨', 'KH', 104.92, 11.56],
      ['老挝', 'LA', 102.63, 17.98],
      ['缅甸', 'MM', 96.15, 16.86],
      ['蒙古', 'MN', 106.91, 47.92],
      ['格鲁吉亚', 'GE', 44.79, 41.72],
      ['亚美尼亚', 'AM', 44.51, 40.18],
      ['阿塞拜疆', 'AZ', 49.87, 40.41],
      ['塞浦路斯', 'CY', 33.38, 35.18],
      ['马耳他', 'MT', 14.51, 35.9],
      ['哥斯达黎加', 'CR', -84.1, 9.93],
      ['巴拿马', 'PA', -79.52, 8.98],
      ['哥伦比亚', 'CO', -74.07, 4.71],
      ['秘鲁', 'PE', -77.04, -12.05],
      ['乌拉圭', 'UY', -56.16, -34.9],
      ['巴拉圭', 'PY', -57.63, -25.26],
      ['玻利维亚', 'BO', -68.12, -16.5],
      ['厄瓜多尔', 'EC', -78.52, -0.18],
      ['委内瑞拉', 'VE', -66.88, 10.49],
      ['埃及', 'EG', 31.24, 30.04],
      ['摩洛哥', 'MA', -7.59, 33.57],
      ['尼日利亚', 'NG', 3.38, 6.52],
      ['肯尼亚', 'KE', 36.82, -1.29],
      ['突尼斯', 'TN', 10.18, 36.81],
      ['沙特', 'SA', 46.68, 24.71],
      ['卡塔尔', 'QA', 51.53, 25.29],
      ['科威特', 'KW', 47.98, 29.38],
      ['巴林', 'BH', 50.59, 26.23],
      ['阿曼', 'OM', 58.41, 23.59],
      ['约旦', 'JO', 35.93, 31.95],
      ['黎巴嫩', 'LB', 35.5, 33.89],
      ['伊拉克', 'IQ', 44.37, 33.32],
      ['伊朗', 'IR', 51.39, 35.69],
      ['阿富汗', 'AF', 69.21, 34.56],
      ['乌兹别克斯坦', 'UZ', 69.28, 41.3],
    ].map(([name, code, lon, lat]) => [name, { name, code, lon, lat }])
  );
  const regionList = byId('regionList');
  const order = byId('orderRegions');
  const allRegions = byId('allRegions');
  const shortListSize = 9;
  let expanded = false;
  let regions = [];
  let measurements;
  let reportVersion;
  order.disabled = true;

  function showNetwork(entries, version) {
    regions = entries.map(([name, count]) => {
      const center = centers.get(name) || [...centers.values()].find((item) => item.code === name);
      return {
        name: center?.name || name,
        count,
        code: center?.code || name,
        lon: center?.lon,
        lat: center?.lat,
      };
    });
    setMetric('metricRegions', regions.length, '个');
    byId('regionEmpty').hidden = true;
    reportVersion = version;
    byId('regionHint').textContent = '按普通线路统计，点按地区查看延迟和下载速度。地球上的连线为分布示意。';
    renderRegions();
    document.dispatchEvent(new CustomEvent('nodepool:ready', { detail: regions }));
  }
  function renderRegions() {
    const kind = order.value;
    const before = new Map();
    if (!reduced.matches && Element.prototype.animate) {
      for (const button of regionList.children) {
        before.set(button.dataset.region, button.getBoundingClientRect());
      }
    }
    const ranking = regions.slice().sort((a, b) => {
      if (kind === 'delay') return a.delay - b.delay || b.count - a.count;
      if (kind === 'speed') return b.speed - a.speed || b.count - a.count;
      return b.count - a.count;
    });
    const highest = Math.max(...ranking.map((r) => r[kind]));
    const visible = expanded ? ranking : ranking.slice(0, shortListSize);
    const buttons = visible.map((item) => {
      const button = element('button');
      button.type = 'button';
      button.dataset.region = item.code;
      const detail = element('span', null, 'region-row');
      let label = num(item.count) + ' 条';
      if (kind === 'delay' && item.delay != null) label += ' · 最低 ' + num(item.delay) + ' ms';
      if (kind === 'speed' && item.speed != null) label += ' · 最高 ' + item.speed.toFixed(2) + ' MB/s';
      const bar = element('span', null, 'region-bar');
      const fill = element('span');
      fill.style.width = (item[kind] / highest) * 100 + '%';
      fill.dataset.kind = kind;
      bar.append(fill);
      detail.append(element('strong', item.name), element('small', label), bar);
      const arrow = document.querySelector('.repo-link .i-out').cloneNode(true);
      button.append(element('span', item.code, 'code'), detail, arrow);
      button.addEventListener('click', () => openRegion(item));
      return button;
    });
    regionList.replaceChildren(...buttons);
    allRegions.hidden = ranking.length <= shortListSize;
    allRegions.setAttribute('aria-expanded', String(expanded));
    allRegions.firstChild.textContent = expanded
      ? '收起地区 '
      : '查看全部 ' + num(regions.length) + ' 个地区 ';
    if (before.size) {
      // Measure both layouts before playing any movements. A second sort starts
      // from the actual, possibly mid-animation, position of each region.
      const after = buttons.map((button) => button.getBoundingClientRect());
      buttons.forEach((button, i) => {
        const first = before.get(button.dataset.region);
        const last = after[i];
        if (!first) {
          button.animate(
            [
              { opacity: 0, transform: 'translateY(8px)' },
              { opacity: 1, transform: 'none' },
            ],
            {
              duration: 300,
              easing: settle,
            }
          );
          return;
        }
        const from = 'translate(' + (first.left - last.left) + 'px,' + (first.top - last.top) + 'px)';
        if (first.left === last.left && first.top === last.top) return;
        button.animate([{ transform: from }, { transform: 'none' }], { duration: 400, easing: settle });
      });
    }
  }
  whenSeen([regionList], (list) => list.classList.add('plotted'));
  allRegions.addEventListener('click', () => {
    expanded = !expanded;
    renderRegions();
    if (!expanded) byId('nodes').scrollIntoView({ block: 'start' });
  });
  order.addEventListener('change', renderRegions);

  async function getMeasurements() {
    const response = await fetch('./alive.json', { cache: 'no-store' });
    if (!response.ok) throw new Error('No measurements');
    const rows = await response.json();
    if (!Array.isArray(rows) || rows.length !== regions.reduce((n, r) => n + r.count, 0))
      throw new Error('Outdated results');
    const byCode = new Map(regions.map((r) => [r.code, []]));
    const times = reportVersion.google_recheck;
    const start = Date.parse(times?.started_at || reportVersion.generated_at);
    const end = Date.parse(times?.finished_at || reportVersion.finished_at);
    if (!Number.isFinite(start) || !Number.isFinite(end) || start > end)
      throw new Error('Invalid measurement period');
    for (const row of rows) {
      const checked = Date.parse(row?.google_checked_at);
      if (
        !row ||
        !byCode.has(row.region) ||
        row.google_ok !== true ||
        !Number.isFinite(row.google_ms) ||
        row.google_ms < 0 ||
        !Number.isFinite(row.mbps) ||
        row.mbps <= 0 ||
        !Number.isFinite(checked) ||
        checked < start ||
        checked > end ||
        !/^[a-z0-9-]{1,20}$/i.test(row.type)
      ) {
        throw new Error('Incomplete measurements');
      }
      // Only show the short public suffix people can look for inside their app.
      const suffix = / ([0-9a-f]{6,12})$/i.exec(row.name)?.[1];
      const samples = row.mbps_each_round;
      const complete =
        Array.isArray(samples) && samples.length === 3 && samples.every((x) => Number.isFinite(x) && x >= 0);
      byCode.get(row.region).push({
        type: row.type,
        delay: row.google_ms,
        speed: row.mbps,
        suffix: suffix && String(row.id).startsWith(suffix) ? suffix : '',
        samples: complete ? samples : [],
      });
    }
    if (regions.some((region) => byCode.get(region.code).length !== region.count))
      throw new Error('Outdated regions');
    for (const region of regions) {
      region.rows = byCode.get(region.code).sort((a, b) => a.delay - b.delay);
      region.speed = Math.max(...region.rows.map((row) => row.speed));
      region.delay = region.rows[0].delay;
    }
    order.disabled = false;
    document.dispatchEvent(new CustomEvent('nodepool:measured', { detail: regions }));
  }
  function loadMeasurements() {
    if (!measurements) {
      measurements = getMeasurements().catch(() => {
        measurements = null;
        return false;
      });
    }
    return measurements;
  }
  document.addEventListener('nodepool:ready', loadMeasurements);
  document.addEventListener('nodepool:region', (event) => {
    const code = event.detail?.code ?? event.detail;
    const region = regions.find((item) => item.code === code);
    if (region) openRegion(region, event.detail.row);
  });
  async function openRegion(item, selected) {
    const summary = element('div', null, 'dialog-summary');
    summary.append(
      element('span', item.code, 'region-tag'),
      element('strong', num(item.count) + ' 条普通线路')
    );
    const hint = element(
      'p',
      item.count > 1
        ? '选择该地区后，默认在同区可用线路间切换。'
        : '该地区仅有一条线路，失效时需要手动换区。',
      'note'
    );
    const data = element('div');
    const pending = element('p', '正在读取最近一次实测…');
    data.append(pending);
    const subscription = element('a', '获取按地区选线订阅', 'button primary');
    subscription.href = '#subscriptions';
    subscription.addEventListener('click', () => {
      dialog.close();
      if (byId('panorama').open) byId('panorama').close();
    });
    if (item.lon != null && !byId('earthControls').hidden && !byId('panorama').open) {
      const focus = element('button', '定位到地球', 'text-link');
      focus.type = 'button';
      focus.addEventListener('click', () => {
        dialog.close();
        document.dispatchEvent(new CustomEvent('nodepool:focus', { detail: item.code }));
        if (!byId('panorama').open) {
          byId('orb').focus({ preventScroll: true });
          window.scrollTo({ top: 0 });
        }
      });
      summary.append(focus);
    }
    openDialog(item.name, [summary, hint, data, subscription]);
    await loadMeasurements();
    if (!data.isConnected || !dialog.open) return;
    if (!item.rows) {
      pending.textContent = '实测明细正在同步，请稍后重试。';
      return;
    }
    const table = element('table', null, 'node-table');
    const header = table.createTHead().insertRow();
    for (const name of ['协议 / 尾号', 'Google 延迟', '下载速度']) header.append(element('th', name));
    const body = table.createTBody();
    const ranked = item.rows.slice();
    if (order.value === 'speed') ranked.sort((a, b) => b.speed - a.speed);
    const current = ranked.indexOf(selected);
    if (current >= 0) {
      ranked.splice(current, 1);
      ranked.unshift(selected);
      hint.textContent = '图中选中的线路已置顶。' + hint.textContent;
    }
    for (const value of ranked) {
      const line = body.insertRow();
      if (value === selected) line.setAttribute('aria-current', 'true');
      const type = line.insertCell();
      type.textContent = value.type;
      if (value.suffix) type.append(element('code', value.suffix));
      line.insertCell().textContent = num(value.delay) + ' ms';
      const speed = line.insertCell();
      speed.textContent = value.speed.toFixed(2) + ' MB/s';
      if (value.samples.length) {
        const samples = element('div', null, 'triple');
        const high = Math.max(...value.samples);
        const desc = '三轮下载 ' + value.samples.map((x) => x.toFixed(2)).join(' / ') + ' MB/s';
        samples.setAttribute('aria-label', desc);
        samples.title = desc;
        samples.setAttribute('role', 'img');
        value.samples.forEach((sample) => {
          const bar = element('i');
          bar.style.height = 3 + (sample / Math.max(high, 0.001)) * 12 + 'px';
          samples.append(bar);
        });
        speed.prepend(samples);
      }
    }
    const timing = dateText(reportVersion.google_recheck?.finished_at || reportVersion.finished_at);
    const sort = order.value === 'speed' ? '速度降序' : '延迟升序';
    const sortNote = ranked.length > 1 ? ' · ' + (current >= 0 ? '其余按' : '') + sort : '';
    data.replaceChildren(
      table,
      element('p', timing + ' 发布端检测' + sortNote + '。速度为完整测速的三轮中位数。')
    );
  }

  let toastTimer;
  function showToast(message) {
    const toast = byId('toast');
    if (dialog.open) dialog.append(toast);
    toast.textContent = message;
    toast.classList.add('show');
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => toast.classList.remove('show'), 2200);
  }
  document.addEventListener('nodepool:atlas-unavailable', () => showToast('地图加载失败，可稍后再试。'));
  async function copyAddress(url, button) {
    try {
      await navigator.clipboard.writeText(url);
    } catch {
      const field = element('textarea');
      field.value = url;
      field.readOnly = true;
      field.style.cssText = 'position:fixed;opacity:0;top:0;left:0';
      const prior = document.activeElement;
      (dialog.open ? dialog : document.body).append(field);
      let copied = false;
      try {
        field.select();
        copied = document.execCommand('copy');
      } catch {
        // The address can still be selected directly on the card.
      } finally {
        field.remove();
        prior?.focus({ preventScroll: true });
      }
      if (!copied) return showToast('请长按明文地址复制');
    }
    const source = Object.values(sources).find((item) => url.startsWith(item.root));
    if (button.isConnected && (!button.dataset.copy || button.dataset.copy === url)) {
      clearConfirmation(button);
      button.classList.add('copied');
      confirmations.set(
        button,
        setTimeout(() => clearConfirmation(button), 1750)
      );
    }
    showToast(source ? '已复制 ' + source.name + ' 地址' : '订阅地址已复制');
  }
  for (const option of subscriptions) {
    option.copy.hidden = false;
    option.copy.addEventListener('click', () => copyAddress(option.copy.dataset.copy, option.copy));
  }
})();
