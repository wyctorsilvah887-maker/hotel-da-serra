// Troque pelo número real do hotel, só dígitos, com 55 e DDD.
const WHATSAPP = "";
document.documentElement.classList.add("js");
const still = matchMedia("(prefers-reduced-motion: reduce)");

const form = document.querySelector("form");
if (form) form.addEventListener("submit", e => {
  e.preventDefault();
  const d = new FormData(form), out = form.querySelector("output");
  if (d.get("saida") <= d.get("chegada")) { out.textContent = "A data de saída precisa ser depois da chegada."; return; }
  const br = s => s.split("-").reverse().join("/");
  const msg = `Olá! Quero consultar o ${d.get("quarto")} de ${br(d.get("chegada"))} a ${br(d.get("saida"))}, para ${d.get("pessoas")} pessoa(s).`;
  if (WHATSAPP) location.href = `https://wa.me/${WHATSAPP}?text=${encodeURIComponent(msg)}`;
  else out.textContent = "Site de demonstração, o WhatsApp do hotel ainda não foi cadastrado. Mensagem pronta: " + msg;
});

const canvas = document.querySelector("canvas");
if (canvas) {
  const g = canvas.getContext("2d"), stage = canvas.parentElement, day = stage.parentElement;
  const chapters = [...stage.querySelectorAll(".chapter")], clock = stage.querySelector(".clock");
  // hora, céu alto, céu baixo, serra longe, serra perto, neblina (0 a 1)
  const keys = [
    [6, "#c3d2d4", "#ecdcd2", "#a9bbb6", "#1d332b", 1],
    [12, "#a9d0e0", "#e8efe6", "#8fb0a0", "#1f4434", .2],
    [17.6, "#c9b4c0", "#f2b183", "#9b7f86", "#2a2b30", .35],
    [22, "#0a1424", "#1c2e45", "#1b2b3d", "#04090d", .15]];
  const rgb = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16));
  const mix = (a, b, k) => { const x = rgb(a), y = rgb(b); return `rgb(${x.map((v, i) => Math.round(v + (y[i] - v) * k))})`; };
  let W, H, p = 0, px = -999, py = -999, visible = true;
  const size = () => { const r = Math.min(devicePixelRatio, 1.5); W = canvas.clientWidth; H = canvas.clientHeight; canvas.width = W * r; canvas.height = H * r; g.setTransform(r, 0, 0, r, 0, 0); };
  const ridge = (x, n) => Math.sin(x * 2.1 + n * 3) * .5 + Math.sin(x * 5.3 + n * 7) * .22 + Math.sin(x * 13 + n) * .07 + Math.sin(x * 37 + n * 2) * .018;
  function draw(ms) {
    const s = p * 3, i = Math.min(2, Math.floor(s)), k = s - i, a = keys[i], b = keys[i + 1];
    const fog = a[5] + (b[5] - a[5]) * k, night = Math.max(0, p * 3 - 2), t = still.matches ? 0 : ms / 1000;
    const sky = g.createLinearGradient(0, 0, 0, H * .8);
    sky.addColorStop(0, mix(a[1], b[1], k)); sky.addColorStop(1, mix(a[2], b[2], k));
    g.fillStyle = sky; g.fillRect(0, 0, W, H);
    g.fillStyle = `rgba(255,255,255,${night})`;
    for (let n = 0; n < 130; n++) { g.globalAlpha = night * (.5 + .5 * Math.sin(t + n)); g.fillRect((n * 137.5) % W, (n * 71.3) % (H * .55), 1.6, 1.6); }
    g.globalAlpha = 1;
    g.fillStyle = night > .5 ? "#e8edf2" : "rgba(255,244,222,.95)";
    g.beginPath(); g.arc(W * (.68 + p * .22), H * (.56 - Math.sin(Math.min(1, p * 1.2) * Math.PI) * .2), Math.min(W, H) * .045, 0, 7); g.fill();
    for (let n = 0; n < 5; n++) {
      const depth = n / 4, base = H * (.6 + depth * .26);
      g.fillStyle = mix(mix2(a[3], a[4], depth), mix2(b[3], b[4], depth), k);
      g.beginPath(); g.moveTo(0, H);
      for (let x = 0; x <= W + 8; x += 8) g.lineTo(x, base - ridge(x / 900, n) * H * .15);
      g.lineTo(W, H); g.fill();
      if (n < 4) for (let c = 0; c < 4; c++) {
        const r = W * .28 + c * 40, x = ((c * 0.31 + n * .17) * W + t * (6 + n * 3)) % (W + r * 2) - r, y = base + H * .04 + Math.sin(t * .4 + c + n) * 6;
        const near = Math.max(0, 1 - Math.hypot(x - px, y - py) / 320);
        const light = 238 - night * 190;
        const m = g.createRadialGradient(x, y, 0, x, y, r);
        m.addColorStop(0, `rgba(${light},${light + 4},${light + 6},${fog * .75 * (1 - near * .8)})`);
        m.addColorStop(1, `rgba(${light},${light + 4},${light + 6},0)`);
        g.save(); g.translate(x, y); g.scale(1, .24); g.translate(-x, -y); g.fillStyle = m; g.fillRect(x - r, y - r, r * 2, r * 2); g.restore();
      }
    }
    const h = a[0] + (b[0] - a[0]) * k;
    clock.textContent = `${String(Math.floor(h)).padStart(2, "0")}:${String(Math.floor(h % 1 * 60)).padStart(2, "0")}`;
  }
  function mix2(a, b, k) { const x = rgb(a), y = rgb(b); return "#" + x.map((v, i) => Math.round(v + (y[i] - v) * k).toString(16).padStart(2, "0")).join(""); }
  function scrolled() {
    const r = day.getBoundingClientRect();
    p = still.matches ? 0 : Math.min(1, Math.max(0, -r.top / (r.height - innerHeight)));
    const c = Math.round(p * 3);
    chapters.forEach((el, i) => el.classList.toggle("on", i === c));
    stage.classList.toggle("night", p > .78);
  }
  addEventListener("scroll", scrolled, { passive: true });
  addEventListener("resize", () => { size(); scrolled(); draw(0); });
  stage.addEventListener("pointermove", e => { const r = canvas.getBoundingClientRect(); px = e.clientX - r.left; py = e.clientY - r.top; });
  new IntersectionObserver(([e]) => visible = e.isIntersecting).observe(stage);
  size(); scrolled(); draw(0);
  let last = 0;
  const loop = ms => { if (visible && !still.matches && ms - last > 32) { draw(ms); last = ms; } requestAnimationFrame(loop); };
  requestAnimationFrame(loop);
}
