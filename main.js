// Small, dependency-free UI helpers shared across pages.

function initTabs() {
    const tabButtons = document.querySelectorAll(".tab-btn");
    if (!tabButtons.length) return;

    tabButtons.forEach((btn) => {
        btn.addEventListener("click", () => {
            const target = btn.getAttribute("data-tab");

            document.querySelectorAll(".tab-btn").forEach((b) => b.classList.remove("active"));
            document.querySelectorAll(".tab-panel").forEach((p) => p.classList.remove("active"));

            btn.classList.add("active");
            const panel = document.getElementById(target);
            if (panel) panel.classList.add("active");
        });
    });
}

function animateConfidenceBars() {
    document.querySelectorAll(".confidence-bar-fill").forEach((el) => {
        const target = el.getAttribute("data-width") || "0";
        requestAnimationFrame(() => {
            el.style.width = target + "%";
        });
    });
}

function initImagePreview() {
    const input = document.getElementById("leaf_image");
    const preview = document.getElementById("imagePreview");
    if (!input || !preview) return;

    input.addEventListener("change", () => {
        const file = input.files && input.files[0];
        if (!file) {
            preview.style.display = "none";
            return;
        }
        const reader = new FileReader();
        reader.onload = (e) => {
            preview.src = e.target.result;
            preview.style.display = "block";
        };
        reader.readAsDataURL(file);
    });
}

function autoDismissFlashes() {
    document.querySelectorAll(".flash").forEach((el) => {
        setTimeout(() => {
            el.style.transition = "opacity 0.4s";
            el.style.opacity = "0";
            setTimeout(() => el.remove(), 400);
        }, 5000);
    });
}

document.addEventListener("DOMContentLoaded", () => {
    initTabs();
    animateConfidenceBars();
    initImagePreview();
    autoDismissFlashes();
});
