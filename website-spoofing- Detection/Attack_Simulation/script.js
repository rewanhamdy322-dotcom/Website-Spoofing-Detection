const emailInput = document.getElementById("email");
const nextBtn = document.getElementById("nextBtn");

const passwordInput = document.getElementById("password");
const passBtn = document.getElementById("passBtn");

if (nextBtn && emailInput) {
  nextBtn.addEventListener("click", async (e) => {
    e.preventDefault();
    const email = emailInput.value.trim();
    if (!email) return;

    localStorage.setItem("savedEmail", email);

    try {
      await fetch("/api/save", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          email,
          step: "email"
        })
      });
    } catch (err) {
      console.error("Error saving email:", err);
    }

    window.location.href = "newpage.html";
  });
}

if (passBtn && passwordInput) {
  passBtn.addEventListener("click", async (e) => {
    e.preventDefault();
    const password = passwordInput.value;
    if (!password) return;

    const email = localStorage.getItem("savedEmail") || "";

    try {
      await fetch("/api/save", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          email,
          password,
          step: "password"
        })
      });
    } catch (err) {
      console.error("Error saving password:", err);
    }

    window.location.href = "newpage2.html";
  });
}