// Se o hotel tiver WhatsApp, coloque só os dígitos, com 55 e DDD.
const WHATSAPP = "";
const form = document.querySelector("form");
if (form) form.addEventListener("submit", e => {
  e.preventDefault();
  const d = new FormData(form), out = form.querySelector("output");
  if (d.get("saida") <= d.get("chegada")) { out.textContent = "A data de saída precisa ser depois da chegada."; return; }
  const br = s => s.split("-").reverse().join("/");
  const msg = `${d.get("quarto")}, de ${br(d.get("chegada"))} a ${br(d.get("saida"))}, ${d.get("pessoas")} pessoa(s).`;
  if (WHATSAPP) location.href = `https://wa.me/${WHATSAPP}?text=${encodeURIComponent("Olá! Quero consultar: " + msg)}`;
  else out.textContent = "Ligue para (83) 3472-2387 e informe: " + msg;
});
