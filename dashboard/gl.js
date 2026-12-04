// ---------- dùng chung
window.GL = (() => {
  const vi = d3.formatLocale({ decimal: ',', thousands: '.', grouping: [3], currency: ['', ' đ'] });
  const parse = (s) => (s ? new Date(String(s) + (String(s).length === 10 ? 'T00:00:00Z' : '')) : null);
  const ST = { chua: 'Chưa làm', dang_lam: 'Đang làm', cho: 'Chờ duyệt / quyết', xong: 'Xong' };
  const NEXT = { chua: 'dang_lam', dang_lam: 'cho', cho: 'xong', xong: 'chua' };
  const W = { xong: 1, dang_lam: null, cho: 0, chua: 0 };
  return {
    int: vi.format(',d'), pct: vi.format('.0%'), parse, ST, NEXT, W,
    day: d3.utcFormat('%d/%m'), dayFull: d3.utcFormat('%d/%m/%Y'),
    filter: 'all',
    loading: (...ids) => ids.some((id) => dash.data(id).status === 'loading'),
    tip(box) {
      let t = box.querySelector(':scope > .gl-tip');
      if (!t) { t = document.createElement('div'); t.className = 'gl-tip'; t.hidden = true; box.appendChild(t); }
      return {
        show(ev, lines) {
          t.replaceChildren(...lines.map(([b, s], i) => { const d = document.createElement('div'); const bb = document.createElement(i === 0 ? 'b' : 'span'); bb.textContent = b; d.appendChild(bb); if (s != null) d.append(' ' + s); return d; }));
          t.hidden = false;
          const r = box.getBoundingClientRect(); let x = ev.clientX - r.left + 12, y = ev.clientY - r.top + 12;
          const tw = t.offsetWidth, th = t.offsetHeight;
          if (x + tw > r.width) x = Math.max(0, ev.clientX - r.left - tw - 12);
          if (y + th > r.height) y = Math.max(0, ev.clientY - r.top - th - 12);
          t.style.left = x + 'px'; t.style.top = y + 'px';
        },
        hide() { t.hidden = true; },
      };
    },
  };
})();
// ---------- phép tính (người đọc xem được công thức trong Nguồn)
dash.calc('tong_quan', {
  title: 'Tổng hợp việc',
  description: 'Đếm việc theo trạng thái; tiến độ = (việc xong + phần đã làm của việc đang làm) / tổng việc.',
  inputs: ['viec'],
  fn: (viec) => {
    const n = (s) => viec.filter((v) => v.trang_thai === s).length;
    const done = viec.reduce((a, v) => a + (v.trang_thai === 'xong' ? 1 : v.trang_thai === 'dang_lam' ? Number(v.tien_do ?? 0.5) : 0), 0);
    return [{ tong: viec.length, xong: n('xong'), dang_lam: n('dang_lam'), cho: n('cho'), chua: n('chua'), tien_do: viec.length ? done / viec.length : 0 }];
  },
});
dash.calc('tien_do_moc', {
  title: 'Tiến độ từng mốc',
  description: 'Với mỗi mốc: số việc, số việc xong và tiến độ theo cùng cách tính với tổng hợp.',
  inputs: ['moc', 'viec'],
  fn: (moc, viec) => moc.slice().sort((a, b) => Number(a.thu_tu) - Number(b.thu_tu)).map((m) => {
    const vs = viec.filter((v) => v.moc === m.id);
    const done = vs.reduce((a, v) => a + (v.trang_thai === 'xong' ? 1 : v.trang_thai === 'dang_lam' ? Number(v.tien_do ?? 0.5) : 0), 0);
    return { id: m.id, ten: m.ten, bat_dau: m.bat_dau, ket_thuc: m.ket_thuc, nguoi_duyet: m.nguoi_duyet, so_viec: vs.length, so_xong: vs.filter((v) => v.trang_thai === 'xong').length, tien_do: vs.length ? done / vs.length : 0 };
  }),
});
dash.calc('moc_hien_tai', {
  title: 'Mốc đang diễn ra',
  description: 'Mốc có ngày hôm nay nằm giữa ngày bắt đầu và ngày kết thúc (hoặc mốc kế tiếp nếu đang ở khoảng trống), và số ngày còn lại đến hết mốc.',
  inputs: ['moc'],
  fn: (moc) => {
    const today = new Date(); const t0 = Date.UTC(today.getFullYear(), today.getMonth(), today.getDate());
    const ms = moc.slice().sort((a, b) => String(a.bat_dau).localeCompare(String(b.bat_dau)));
    const p = (s) => Date.parse(s + 'T00:00:00Z');
    const cur = ms.find((m) => p(m.bat_dau) <= t0 && t0 <= p(m.ket_thuc)) || ms.find((m) => p(m.bat_dau) > t0) || ms[ms.length - 1];
    if (!cur) return [];
    return [{ ten: cur.ten, bat_dau: cur.bat_dau, ket_thuc: cur.ket_thuc, con_ngay: Math.max(0, Math.round((p(cur.ket_thuc) - t0) / 864e5)) }];
  },
});
dash.calc('kc_tong', {
  title: 'Tổng KC và lỗi hay gặp',
  description: 'Cộng KC lá và lỗi hay gặp của 5 lớp.',
  inputs: ['kc_lop'],
  fn: (kc_lop) => [{ kc_la: d3.sum(kc_lop, (r) => Number(r.kc_la)), loi_hay_gap: d3.sum(kc_lop, (r) => Number(r.loi_hay_gap)) }],
});
// ---------- câu tóm tắt và thẻ số
const one = (id) => { const d = dash.data(id); return d.status === 'ok' && Array.isArray(d.data) && d.data.length ? d.data[0] : null; };
const text = (name, id, get) => dash.draw(name, (el) => {
  const st = dash.data(id).status; el.classList.toggle('dash-skeleton', st === 'loading');
  const r = one(id); el.textContent = r ? get(r) : '—';
});
text('take-moc', 'moc_hien_tai', (r) => r.ten);
text('take-xong', 'tong_quan', (r) => GL.int(r.xong));
text('take-tong', 'tong_quan', (r) => GL.int(r.tong));
text('take-pct', 'tong_quan', (r) => GL.pct(r.tien_do));
text('take-cho', 'tong_quan', (r) => GL.int(r.cho));
text('kpi-pct', 'tong_quan', (r) => GL.pct(r.tien_do));
text('kpi-moc', 'moc_hien_tai', (r) => r.ten);
text('kpi-moc-ngay', 'moc_hien_tai', (r) => GL.int(r.con_ngay));
text('kpi-kc', 'kc_tong', (r) => GL.int(r.kc_la));
text('kpi-loi', 'kc_tong', (r) => GL.int(r.loi_hay_gap));
text('kpi-kb', 'so_lieu', (r) => GL.int(Number(r.kich_ban_xong)));
text('kpi-kb-tong', 'so_lieu', (r) => GL.int(Number(r.video_mau_tong)));
text('kpi-vid', 'so_lieu', (r) => GL.int(Number(r.video_mau_xong)));
text('kpi-vid-tong', 'so_lieu', (r) => GL.int(Number(r.video_mau_tong)));
text('kpi-vid-uoc', 'so_lieu', (r) => GL.int(Number(r.video_tong_uoc)));
text('kpi-credit', 'so_lieu', (r) => GL.int(Number(r.credit_con)));
text('kpi-credit-can', 'so_lieu', (r) => GL.int(Number(r.credit_can_mau)));
dash.draw('kpi-pct-bar', (el) => { const r = one('tong_quan'); el.style.width = r ? (Math.max(0, Math.min(1, r.tien_do)) * 100).toFixed(1) + '%' : '0'; });
dash.draw('kpi-vid-bar', (el) => { const r = one('so_lieu'); el.style.width = r && Number(r.video_mau_tong) ? (Math.min(1, Number(r.video_mau_xong) / Number(r.video_mau_tong)) * 100).toFixed(1) + '%' : '0'; });
dash.draw('lg-0', (el) => { el.style.background = dash.colors[0]; });
dash.draw('lg-1', (el) => { el.style.background = dash.colors[1]; });
// ---------- lộ trình (gantt)
dash.draw('gantt', (el) => {
  const d = dash.data('tien_do_moc');
  el.classList.toggle('dash-skeleton', d.status === 'loading');
  if (d.status !== 'ok' || !Array.isArray(d.data) || !d.data.length) {
    el.replaceChildren(); if (d.status === 'error') { const p = document.createElement('p'); p.className = 'gl-empty'; p.textContent = 'Không tải được lộ trình.'; el.appendChild(p); } else if (d.status === 'ok') { const p = document.createElement('p'); p.className = 'gl-empty'; p.textContent = 'Chưa có mốc nào.'; el.appendChild(p); }
    return;
  }
  const rows = d.data; const w = Math.max(280, el.clientWidth);
  const rowH = 58, top = 26, bottom = 10, left = 0, right = 8;
  const h = top + rows.length * rowH + bottom;
  const t0 = d3.min(rows, (r) => GL.parse(r.bat_dau)), t1 = d3.max(rows, (r) => GL.parse(r.ket_thuc));
  const x = d3.scaleUtc().domain([d3.utcDay.offset(t0, -1), d3.utcDay.offset(t1, 2)]).range([left, w - right]);
  el.replaceChildren();
  const svg = d3.select(el).append('svg').attr('viewBox', `0 0 ${w} ${h}`).attr('height', h).attr('role', 'img')
    .attr('aria-label', 'Lộ trình các mốc dự án, mỗi thanh là khoảng thời gian của một mốc, phần tô đậm là tiến độ');
  const ticks = x.ticks(w < 500 ? d3.utcWeek.every(2) : d3.utcWeek.every(1));
  svg.append('g').attr('class', 'gl-axis').attr('transform', `translate(0,${top - 8})`)
    .call(d3.axisTop(x).tickValues(ticks).tickFormat(GL.day).tickSize(0)).call((g) => g.select('.domain').remove());
  svg.append('g').selectAll('line').data(ticks).join('line').attr('x1', (t) => x(t)).attr('x2', (t) => x(t)).attr('y1', top).attr('y2', h - bottom)
    .style('stroke', 'var(--cds-chart-grid)');
  const tip = GL.tip(el);
  const g = svg.append('g').selectAll('g').data(rows).join('g').attr('transform', (r, i) => `translate(0,${top + i * rowH})`);
  g.append('text').attr('x', (r) => Math.max(0, Math.min(x(GL.parse(r.bat_dau)), w - 220))).attr('y', 16).style('font-size', 'var(--cds-font-size-caption)')
    .style('fill', 'var(--color-fg)').style('font-weight', 'var(--cds-font-weight-medium)').text((r) => r.ten);
  const bx = (r) => x(GL.parse(r.bat_dau)), bw = (r) => Math.max(8, x(d3.utcDay.offset(GL.parse(r.ket_thuc), 1)) - x(GL.parse(r.bat_dau)));
  g.append('rect').attr('x', bx).attr('y', 24).attr('width', bw).attr('height', 18).attr('rx', 5)
    .style('fill', 'var(--color-panel)').style('stroke', 'var(--cds-chart-axis)');
  g.append('rect').attr('x', bx).attr('y', 24).attr('width', (r) => bw(r) * Math.max(0, Math.min(1, r.tien_do))).attr('height', 18).attr('rx', 5)
    .style('fill', dash.colors[0]);
  g.append('text').attr('x', (r) => { const e = bx(r) + bw(r) + 6; return e + 60 > w ? bx(r) + bw(r) - 6 : e; })
    .attr('text-anchor', (r) => (bx(r) + bw(r) + 66 > w ? 'end' : 'start')).attr('y', 37)
    .style('font-size', 'var(--cds-font-size-caption)').style('fill', 'var(--cds-text-secondary)').style('font-variant-numeric', 'tabular-nums')
    .text((r) => GL.pct(r.tien_do));
  g.append('rect').attr('x', 0).attr('y', 0).attr('width', w).attr('height', rowH).style('fill', 'transparent')
    .on('pointermove', (ev, r) => tip.show(ev, [[r.ten], ['Thời gian:', `${GL.dayFull(GL.parse(r.bat_dau))} – ${GL.dayFull(GL.parse(r.ket_thuc))}`], ['Việc xong:', `${r.so_xong}/${r.so_viec}`], ['Tiến độ:', GL.pct(r.tien_do)], ['Người duyệt:', r.nguoi_duyet || '—']]))
    .on('pointerleave', () => tip.hide());
  const now = new Date(); const today = new Date(Date.UTC(now.getFullYear(), now.getMonth(), now.getDate()));
  if (today >= x.domain()[0] && today <= x.domain()[1]) {
    const tx = x(today);
    svg.append('line').attr('x1', tx).attr('x2', tx).attr('y1', top - 4).attr('y2', h - bottom).style('stroke', 'var(--cds-chart-status-critical)').style('stroke-width', 1.5);
    svg.append('text').attr('x', tx + 4).attr('y', h - bottom - 2).style('font-size', 'var(--cds-font-size-caption)').style('fill', 'var(--cds-chart-status-critical)').text('Hôm nay');
  }
});
// ---------- bảng việc
document.querySelectorAll('.gl-tab').forEach((b) => b.addEventListener('click', () => {
  GL.filter = b.dataset.f;
  document.querySelectorAll('.gl-tab').forEach((x) => x.setAttribute('aria-pressed', String(x === b)));
  dash.draw('bang-viec');
}));
async function saveStatus(id, s) {
  let ok = true;
  try { const db = await claude.use('db'); if (!db) throw new Error('no db'); await db.doc(`data/team/viec/${id}`).update({ trang_thai: s }); } catch { ok = false; }
  document.querySelectorAll('#viec-unsaved').forEach((p) => { p.hidden = ok; });
}
dash.draw('bang-viec', (tb) => {
  const d = dash.data('viec'), m = dash.data('moc');
  tb.replaceChildren();
  const row1 = (txt, cls) => { const tr = document.createElement('tr'); tr.className = cls || ''; const td = document.createElement('td'); td.colSpan = 4; td.textContent = txt; tr.appendChild(td); tb.appendChild(tr); };
  if (d.status === 'loading' || m.status === 'loading') { row1('Đang tải…', 'gl-group'); return; }
  if (d.status !== 'ok') { row1(d.status === 'error' ? 'Không tải được danh sách việc.' : '—', 'gl-group'); return; }
  const mocs = (m.status === 'ok' ? m.data : []).slice().sort((a, b) => Number(a.thu_tu) - Number(b.thu_tu));
  const order = { cho: 0, dang_lam: 1, chua: 2, xong: 3 };
  const list = d.data.filter((v) => GL.filter === 'all' || v.trang_thai === GL.filter);
  if (!list.length) { row1('Không có việc nào ở trạng thái này.', 'gl-group'); return; }
  const groups = mocs.map((mm) => [mm, list.filter((v) => v.moc === mm.id)]);
  const other = list.filter((v) => !mocs.some((mm) => mm.id === v.moc));
  if (other.length) groups.push([{ ten: 'Khác' }, other]);
  for (const [mm, vs] of groups) {
    if (!vs.length) continue;
    row1(mm.ten, 'gl-group');
    vs.sort((a, b) => (Number(a.thu_tu) || 0) - (Number(b.thu_tu) || 0)).forEach((v) => {
      const tr = document.createElement('tr'); tr.dataset.key = encodeURIComponent(v.id);
      const td1 = document.createElement('td'); const t = document.createElement('div'); t.className = 'gl-task'; t.textContent = v.ten; td1.appendChild(t);
      if (v.ghi_chu) { const n = document.createElement('div'); n.className = 'gl-task-note'; n.textContent = v.ghi_chu; td1.appendChild(n); }
      const td2 = document.createElement('td'); td2.textContent = v.nguoi || '—';
      const td3 = document.createElement('td'); td3.className = 'gl-num'; const hd = GL.parse(v.han); td3.textContent = hd ? GL.day(hd) : '—';
      const td4 = document.createElement('td'); const b = document.createElement('button'); b.type = 'button'; b.className = 'gl-chip'; b.dataset.s = v.trang_thai;
      b.textContent = GL.ST[v.trang_thai] || v.trang_thai || '—';
      if (v.trang_thai === 'dang_lam' && v.tien_do != null) b.textContent += ' · ' + GL.pct(Number(v.tien_do));
      b.setAttribute('aria-label', `Trạng thái: ${b.textContent}. Bấm để chuyển sang ${GL.ST[GL.NEXT[v.trang_thai]] || 'Chưa làm'}`);
      b.onclick = () => saveStatus(v.id, GL.NEXT[v.trang_thai] || 'chua');
      td4.appendChild(b);
      tr.append(td1, td2, td3, td4); tb.appendChild(tr);
    });
  }
});
// ---------- biểu đồ danh mục KC
dash.draw('chart-lop', (el) => {
  const d = dash.data('kc_lop');
  el.classList.toggle('dash-skeleton', d.status === 'loading');
  if (d.status !== 'ok' || !Array.isArray(d.data)) { el.replaceChildren(); if (d.status === 'error') { const p = document.createElement('p'); p.className = 'gl-empty'; p.textContent = 'Không tải được số liệu theo lớp.'; el.appendChild(p); } return; }
  const rows = d.data; const w = Math.max(260, el.clientWidth);
  const keys = [['kc_la', 'KC lá'], ['loi_hay_gap', 'Lỗi hay gặp']];
  const band = 44, top = 4, left = 52, right = 40, h = top + rows.length * band + 4;
  const x = d3.scaleLinear().domain([0, d3.max(rows, (r) => Math.max(Number(r.kc_la), Number(r.loi_hay_gap))) || 1]).nice().range([left, w - right]);
  el.replaceChildren();
  const svg = d3.select(el).append('svg').attr('viewBox', `0 0 ${w} ${h}`).attr('height', h).attr('role', 'img')
    .attr('aria-label', 'Số KC lá và số lỗi hay gặp của từng lớp từ 1 đến 5');
  const tip = GL.tip(el);
  const g = svg.append('g').selectAll('g').data(rows).join('g').attr('transform', (r, i) => `translate(0,${top + i * band})`);
  g.append('text').attr('x', 0).attr('y', band / 2 + 4).style('font-size', 'var(--cds-font-size-caption)').style('fill', 'var(--cds-text-secondary)').text((r) => r.lop);
  keys.forEach(([k], j) => {
    g.append('rect').attr('x', left).attr('y', 6 + j * 16).attr('height', 13).attr('rx', 3).attr('width', (r) => Math.max(1, x(Number(r[k])) - left)).style('fill', dash.colors[j]);
    g.append('text').attr('x', (r) => x(Number(r[k])) + 5).attr('y', 6 + j * 16 + 11).style('font-size', 'var(--cds-font-size-caption)').style('fill', 'var(--cds-text-secondary)')
      .style('font-variant-numeric', 'tabular-nums').text((r) => GL.int(Number(r[k])));
  });
  g.append('rect').attr('x', 0).attr('width', w).attr('height', band).style('fill', 'transparent')
    .on('pointermove', (ev, r) => tip.show(ev, [[r.lop], ['KC lá:', GL.int(Number(r.kc_la))], ['Lỗi hay gặp:', GL.int(Number(r.loi_hay_gap))], ['Số học / Hình học, đo lường / Thống kê:', `${r.so_hoc} / ${r.hinh_hoc_do_luong} / ${r.thong_ke}`]]))
    .on('pointerleave', () => tip.hide());
});
dash.draw('chart-khuon', (el) => {
  const d = dash.data('kc_khuon');
  el.classList.toggle('dash-skeleton', d.status === 'loading');
  if (d.status !== 'ok' || !Array.isArray(d.data)) { el.replaceChildren(); if (d.status === 'error') { const p = document.createElement('p'); p.className = 'gl-empty'; p.textContent = 'Không tải được số liệu theo khuôn.'; el.appendChild(p); } return; }
  const rows = d.data.slice().sort((a, b) => Number(b.so_kc) - Number(a.so_kc));
  const w = Math.max(260, el.clientWidth); const band = 30, top = 4;
  el.replaceChildren();
  const svg = d3.select(el).append('svg').attr('role', 'img').attr('aria-label', 'Số KC lá theo từng khuôn video');
  const probe = svg.append('g').selectAll('text').data(rows).join('text').style('font-size', 'var(--cds-font-size-caption)').text((r) => r.khuon);
  const left = Math.ceil(d3.max(probe.nodes(), (n) => n.getComputedTextLength()) || 90) + 12; probe.remove();
  const h = top + rows.length * band + 4;
  svg.attr('viewBox', `0 0 ${w} ${h}`).attr('height', h);
  const x = d3.scaleLinear().domain([0, d3.max(rows, (r) => Number(r.so_kc)) || 1]).range([left, w - 36]);
  const tip = GL.tip(el); const total = d3.sum(rows, (r) => Number(r.so_kc));
  const g = svg.append('g').selectAll('g').data(rows).join('g').attr('transform', (r, i) => `translate(0,${top + i * band})`);
  g.append('text').attr('x', left - 10).attr('y', band / 2 + 4).attr('text-anchor', 'end').style('font-size', 'var(--cds-font-size-caption)').style('fill', 'var(--cds-text-secondary)').text((r) => r.khuon);
  g.append('rect').attr('x', left).attr('y', 7).attr('height', band - 14).attr('rx', 3).attr('width', (r) => Math.max(1, x(Number(r.so_kc)) - left)).style('fill', dash.colors[0]);
  g.append('text').attr('x', (r) => x(Number(r.so_kc)) + 5).attr('y', band / 2 + 4).style('font-size', 'var(--cds-font-size-caption)').style('fill', 'var(--cds-text-secondary)').style('font-variant-numeric', 'tabular-nums').text((r) => GL.int(Number(r.so_kc)));
  g.append('rect').attr('width', w).attr('height', band).style('fill', 'transparent')
    .on('pointermove', (ev, r) => tip.show(ev, [[r.khuon], ['Số KC:', GL.int(Number(r.so_kc))], ['Tỉ lệ:', GL.pct(Number(r.so_kc) / total)]]))
    .on('pointerleave', () => tip.hide());
});
// ---------- nhật ký
dash.draw('log', (ul) => {
  const d = dash.data('nhat_ky');
  ul.replaceChildren();
  const empty = (t) => { const li = document.createElement('li'); li.className = 'gl-empty'; li.textContent = t; ul.appendChild(li); };
  if (d.status === 'loading') { empty('Đang tải…'); return; }
  if (d.status !== 'ok') { empty(d.status === 'error' ? 'Không tải được nhật ký.' : '—'); return; }
  if (!d.data.length) { empty('Chưa có cập nhật nào. Viết dòng đầu tiên ở ô bên dưới.'); return; }
  d.data.slice().sort((a, b) => String(b.ngay).localeCompare(String(a.ngay))).slice(0, 30).forEach((r) => {
    const li = document.createElement('li'); li.dataset.key = encodeURIComponent(r.id);
    const tm = document.createElement('time'); const dt = GL.parse(String(r.ngay).slice(0, 10)); tm.textContent = dt ? GL.dayFull(dt) : '—';
    const div = document.createElement('div'); const p = document.createElement('div'); p.textContent = r.noi_dung; const who = document.createElement('div'); who.className = 'who'; who.textContent = r.nguoi || '';
    div.append(p, who); li.append(tm, div); ul.appendChild(li);
  });
});
document.querySelectorAll('#log-form').forEach((f) => f.addEventListener('submit', async (ev) => {
  ev.preventDefault();
  const ta = f.querySelector('textarea'), sel = f.querySelector('select');
  const txt = (ta && ta.value || '').trim(); if (!txt) return;
  let ok = true;
  try {
    const db = await claude.use('db'); if (!db) throw new Error('no db');
    const n = new Date(); const iso = `${n.getFullYear()}-${String(n.getMonth() + 1).padStart(2, '0')}-${String(n.getDate()).padStart(2, '0')}T${String(n.getHours()).padStart(2, '0')}:${String(n.getMinutes()).padStart(2, '0')}`;
    await db.collection('data/team/nhat_ky').add({ ngay: iso, noi_dung: txt.slice(0, 600), nguoi: sel ? sel.value : '' });
    if (ta) ta.value = '';
  } catch { ok = false; }
  f.querySelectorAll('#log-unsaved').forEach((p) => { p.hidden = ok; });
}));
