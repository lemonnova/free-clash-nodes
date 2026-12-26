// Only read files explicitly chosen on this page. Keep their contents in memory.
(() => {
  const byId = id => document.getElementById(id);
  const inputs = [byId("reportFile"), byId("compareFile")];
  const reports = [];
  const count = value => Number.isSafeInteger(value) && value >= 0 && value <= 100000;
  const percent = (part, total) => (part * 100 / total).toLocaleString("zh-CN", {
    maximumFractionDigits: 1
  }) + "%";
  const time = new Intl.DateTimeFormat("zh-CN", {
    timeZone: "Asia/Shanghai", dateStyle: "medium", timeStyle: "short", hourCycle: "h23"
  });
  const reasons = {
    tls: "TLS 握手失败", timeout: "超时", connection: "连接失败", redirect: "重定向",
    challenge: "验证页", consent: "同意页", unexpected_page: "网页内容异常", policy_excluded: "未满足选线条件"
  };

  function valid(report) {
    if (report?.schema !== "free-clash-local/v1" ||
        typeof report.label !== "string" || !report.label.trim() ||
        [...report.label].length > 40 || /[\p{Cc}\p{Cf}]/u.test(report.label) ||
        typeof report.source_sha256 !== "string" || !/^[a-f0-9]{64}$/.test(report.source_sha256) ||
        typeof report.checked_at !== "string" ||
        !/^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(Z|[+-]\d\d:\d\d)$/.test(report.checked_at) ||
        !Number.isFinite(Date.parse(report.checked_at)) || ![1, 2].includes(report.rounds)) {
      return false;
    }

    const { source_count, input_count, passed_count, gemini_passed, failures, regions } = report;
    if (![source_count, input_count, passed_count, gemini_passed].every(count) ||
        !input_count || input_count > source_count || passed_count > input_count ||
        gemini_passed > passed_count || !Array.isArray(regions) || regions.length > 250 ||
        !failures || Array.isArray(failures) || typeof failures !== "object") return false;

    let total = passed_count;
    for (const [key, value] of Object.entries(failures)) {
      if (!count(value) || !/^(?:policy_excluded|(?:204|home|gemini)_(?:tls|timeout|connection|redirect|challenge|consent|unexpected_page|http_\d{3}))$/.test(key)) return false;
      total += value;
    }
    if (total !== input_count) return false;

    let tested = 0;
    let passed = 0;
    const names = new Set();
    for (const row of regions) {
      if (!row || typeof row.region !== "string" || !/^(?:[\u3400-\u9fff]{2,12}|[A-Z]{2})$/.test(row.region) ||
          names.has(row.region) || !count(row.tested) || !row.tested ||
          !count(row.passed) || row.passed > row.tested) return false;
      if (row.passed ? !count(row.best_ms) || !row.best_ms : row.best_ms !== null) return false;
      names.add(row.region);
      tested += row.tested;
      passed += row.passed;
    }
    // Gemini-only additions are outside the regional selectors. Some also qualify as ordinary nodes.
    const extra = passed_count - passed;
    return tested <= input_count && extra >= 0 && extra <= gemini_passed &&
      extra <= input_count - tested && (passed_count === 0 || passed > 0);
  }

  function element(tag, value, css) {
    const node = document.createElement(tag);
    if (value !== undefined) node.textContent = value;
    if (css) node.className = css;
    return node;
  }

  function failureText(report) {
    const fields = Object.entries(report.failures).sort((a, b) => b[1] - a[1]);
    if (!fields.length) return "本次检查的线路全部通过。";
    return fields.map(([key, value]) => {
      if (key === "policy_excluded") return reasons[key] + " " + value;
      const target = { "204": "204 ", home: "首页 ", gemini: "Gemini " }[key.split("_")[0]];
      const reason = key.slice(key.indexOf("_") + 1);
      return target + (reasons[reason] || reason.replace("http_", "HTTP ")) + " " + value;
    }).join(" · ");
  }

  function title(report, index) {
    return (index === 0 ? "A" : "B") + " · " + report.label;
  }

  function summary(report, index) {
    const card = element("article", undefined, "network-summary");
    const live = report.regions.filter(row => row.passed > 0);
    const nearest = live.sort((a, b) => a.best_ms - b.best_ms)[0];
    const measured = report.input_count === report.source_count ? "全量" : "抽测，原订阅 " + report.source_count + " 条";
    const stats = element("div", undefined, "network-rate");
    stats.append(element("strong", percent(report.passed_count, report.input_count)),
      element("span", "保留 " + report.passed_count + " / " + report.input_count + " 条"));
    const best = nearest ? "最低延迟 " + nearest.region + " " + nearest.best_ms + " ms" : "本轮未生成新配置";
    card.append(element("h4", title(report, index)),
      element("p", time.format(new Date(report.checked_at)) + " 北京时间 · " + report.rounds + " 轮 · " + measured),
      stats,
      element("div", "可用地区 " + live.length + " / " + report.regions.length +
        " · Gemini 专项 " + report.gemini_passed + " 条 · " + best, "network-detail"),
      element("p", failureText(report)));
    return card;
  }

  function comparison(a, b) {
    if (!b) return "可再选一份报告，对比相同订阅在两次测试中的表现。";
    if (a.source_sha256 !== b.source_sha256 || a.source_count !== b.source_count) {
      return "两份报告使用的订阅版本不同。以下并列展示各自结果，建议用同一个 YAML 文件重测。";
    }
    if (a.rounds !== b.rounds || [a, b].some(r => r.input_count !== r.source_count)) {
      return "检测轮数不同或包含抽测。请用相同轮数完成全量检测后再比较通过率。";
    }
    if (a.regions.length !== b.regions.length ||
        a.regions.some(row => !b.regions.some(other => row.region === other.region && row.tested === other.tested))) {
      return "地区样本数不一致，以下仅展示各自结果。";
    }
    const delta = (b.passed_count - a.passed_count) * 100 / a.input_count;
    const change = delta === 0 ? "两份通过率相同" :
      "B 比 A " + (delta > 0 ? "高 " : "低 ") + Math.abs(delta).toLocaleString("zh-CN", {maximumFractionDigits: 2}) + " 个百分点";
    const minutes = Math.round(Math.abs(Date.parse(a.checked_at) - Date.parse(b.checked_at)) / 60000);
    return "同一份订阅 · " + a.input_count + " 条 · " + a.rounds + " 轮全量检测。" +
      change + "。两次测试相隔约 " + minutes + " 分钟，节点状态也会随时间变化。";
  }

  function regionCell(row) {
    if (!row) return element("td", "未测", "unmeasured");
    const cell = element("td");
    const info = element("div", undefined, "rate-line");
    info.append(element("span", row.passed + " / " + row.tested),
      element("span", row.passed ? row.best_ms + " ms" : "未通过"));
    const bar = element("div", undefined, "rate-bar");
    const fill = element("div");
    fill.style.width = (100 * row.passed / row.tested) + "%";
    bar.setAttribute("aria-label", "通过率 " + percent(row.passed, row.tested));
    bar.append(fill);
    cell.append(info, bar);
    return cell;
  }

  function table() {
    const data = new Map();
    reports.forEach((report, index) => {
      for (const row of report.regions) {
        if (!data.has(row.region)) data.set(row.region, []);
        data.get(row.region)[index] = row;
      }
    });
    const heading = byId("regionHeading");
    heading.replaceChildren(element("th", "地区"));
    reports.forEach((report, index) => heading.append(element("th", title(report, index))));
    const body = byId("regionRows");
    body.replaceChildren();
    const fastest = rows => rows[0]?.best_ms ?? Infinity;
    const sorted = [...data.entries()].sort((a, b) => fastest(a[1]) - fastest(b[1]));
    for (const [name, rows] of sorted) {
      if (byId("availableOnly").checked && !rows.some(row => row?.passed)) continue;
      const line = element("tr");
      const label = element("th", name);
      label.scope = "row";
      line.append(label);
      reports.forEach((report, index) => line.append(regionCell(rows[index])));
      body.append(line);
    }
    byId("regionTable").hidden = !body.children.length;
    byId("noRegions").hidden = !!body.children.length;
  }

  function render() {
    const [a, b] = reports;
    byId("chooseReport").textContent = a ? "更换报告 A" : "选择复测报告";
    byId("chooseCompare").textContent = b ? "更换报告 B" : "添加对比";
    byId("chooseCompare").hidden = !a;
    byId("clearReports").hidden = !a;
    byId("reportResults").hidden = !a;
    byId("networkSummary").replaceChildren(...reports.map(summary));
    byId("compareNote").textContent = a ? comparison(a, b) : "";
    table();
  }

  const error = byId("reportError");
  let revision = 0;
  inputs.forEach((input, index) => {
    const button = byId(index === 0 ? "chooseReport" : "chooseCompare");
    button.addEventListener("click", () => input.click());
    input.addEventListener("change", async () => {
      const file = input.files[0];
      input.value = "";
      if (!file) return;
      const turn = ++revision;
      error.textContent = "";
      if (file.size > 128 * 1024) {
        error.textContent = "文件超过 128 KB，请选择本机工具生成的 .local-report.json。";
        return;
      }
      try {
        const report = JSON.parse((await file.text()).replace(/^\uFEFF/, ""));
        if (turn !== revision) return;
        if (!valid(report)) throw new Error("invalid report");
        reports[index] = report;
        render();
      } catch {
        if (turn === revision) error.textContent = "报告格式或统计数据有误，请选择工具生成的 .local-report.json。";
      }
    });
  });
  byId("availableOnly").addEventListener("change", table);
  byId("clearReports").addEventListener("click", () => {
    revision++;
    reports.length = 0;
    error.textContent = "";
    byId("availableOnly").checked = false;
    render();
    byId("chooseReport").focus();
  });

  // The offline Windows bundle can carry one dated reference for its exact YAML.
  const reference = byId("referenceReport");
  if (reference) {
    try {
      const report = JSON.parse(reference.textContent);
      if (!valid(report)) throw new Error("invalid reference");
      reports.push(report);
      render();
    } catch {
      error.textContent = "随附的参考报告无法读取，请手动选择报告。";
    }
  }
})();
