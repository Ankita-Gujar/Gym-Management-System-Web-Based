document.addEventListener("DOMContentLoaded", function () {
  // 1. Animate dashboard bars
  document.querySelectorAll(".fill").forEach(function (el) {
    var total = Number(el.dataset.total) || 0;
    var value = Number(el.dataset.value) || 0;
    var pct = total ? (value / total) * 100 : 0;
    setTimeout(function () { el.style.width = pct + "%"; }, 100);
  });

  // 2. Live table filter
  document.querySelectorAll(".live-filter").forEach(function (box) {
    box.addEventListener("input", function () {
      var term = box.value.toLowerCase();
      document.querySelectorAll(box.dataset.filterTable + " tbody tr").forEach(function (row) {
        row.style.display = row.textContent.toLowerCase().includes(term) ? "" : "none";
      });
    });
  });

  // 3. Auto-hide flash messages
  document.querySelectorAll(".alert.success").forEach(function (a) {
    setTimeout(function () { a.style.display = "none"; }, 4000);
  });

  // 4. Contact fields: digits only, max 10
  document.querySelectorAll("input[name='contact']").forEach(function (inp) {
    inp.setAttribute("maxlength", "10");
    inp.setAttribute("inputmode", "numeric");
    inp.addEventListener("input", function () { inp.value = inp.value.replace(/\D/g, ""); });
  });

  // 5. Prevent picking future date of birth / past-only fields
  var today = new Date().toISOString().split("T")[0];
  var dob = document.querySelector("input[name='dob']");
  if (dob) dob.setAttribute("max", today);

  // 6. Confirm before leaving a filled form via Cancel is skipped (kept simple)
});
