document.addEventListener("DOMContentLoaded", () => {
    const addForm = document.querySelector(".add-box");
    const input = addForm.querySelector("input[name='task']");
    const taskTable = document.querySelector("table tbody");

    // Animate existing rows
    const rows = document.querySelectorAll("table tbody tr");
    rows.forEach((row, idx) => {
        row.style.opacity = 0;
        setTimeout(() => row.style.opacity = 1, idx * 100);
    });

    // Hover effect for rows
    document.querySelectorAll("table tbody tr").forEach(row => {
        row.addEventListener("mouseenter", () => {
            row.style.transform = "scale(1.02)";
            row.style.transition = "all 0.2s ease";
            row.style.backgroundColor = "#f2f6ff";
        });
        row.addEventListener("mouseleave", () => {
            row.style.transform = "scale(1)";
            row.style.backgroundColor = "transparent";
        });
    });

    // Status toggle animation
    const statusButtons = document.querySelectorAll(".change-btn");
    statusButtons.forEach(btn => {
        btn.addEventListener("click", e => {
            const row = e.target.closest("tr");
            row.style.backgroundColor = "#d1f7d6";
            row.style.transition = "all 0.4s ease";
        });
    });

    // Dynamic "Add Task" animation
    if (addForm) {
        addForm.addEventListener("submit", e => {
            const value = input.value.trim();
            if (!value) return;
            // Animate input box
            input.style.borderColor = "#007bff";
            input.style.transform = "scale(1.05)";
            setTimeout(() => {
                input.style.transform = "scale(1)";
                input.style.borderColor = "#999";
            }, 200);
        });
    }

    // Optional: fade out "Clear All Tasks"
    const clearBtn = document.querySelector(".clear-btn");
    if (clearBtn) {
        clearBtn.addEventListener("click", e => {
            const rows = document.querySelectorAll("table tbody tr");
            rows.forEach((row, idx) => {
                setTimeout(() => row.style.opacity = 0, idx * 50);
            });
        });
    }
});
