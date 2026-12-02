// Cek Satwa: unggah otomatis setelah file dipilih, dan buka/tutup panel detail per kalimat.
const berkas = document.getElementById("berkas");
if (berkas) berkas.addEventListener("change", () => berkas.files.length && document.getElementById("form-upload").submit());

const split = document.getElementById("split");
function tutup() {
  split.classList.remove("terbuka");
  document.querySelectorAll(".detail").forEach((d) => (d.hidden = true));
  document.querySelectorAll(".satwa tr.dipilih").forEach((r) => r.classList.remove("dipilih"));
}
function buka(no) {
  tutup();
  split.classList.add("terbuka");
  document.getElementById("detail-" + no).hidden = false;
  const baris = document.querySelector(`.satwa tr[data-no="${no}"]`);
  baris.classList.add("dipilih");
  baris.scrollIntoView({ block: "center" });
}
if (split) {
  document.querySelectorAll(".satwa tbody tr").forEach((tr) => {
    tr.addEventListener("click", () => buka(tr.dataset.no));
    tr.addEventListener("keydown", (e) => e.key === "Enter" && buka(tr.dataset.no));
  });
  document.querySelectorAll(".tutup").forEach((b) => b.addEventListener("click", tutup));
  document.addEventListener("keydown", (e) => e.key === "Escape" && tutup());
}

// buka langsung lewat alamat, mis. /satwa?contoh=1#kalimat-14
const m = location.hash.match(/^#kalimat-(\d+)$/);
if (split && m && document.getElementById("detail-" + m[1])) buka(m[1]);
