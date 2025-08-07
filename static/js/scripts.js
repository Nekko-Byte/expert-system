document.addEventListener("DOMContentLoaded", function () {
  const forms = document.querySelectorAll(".needs-validation");

  // Валидация форм
  Array.from(forms).forEach((form) => {
    form.addEventListener(
      "submit",
      function (event) {
        if (!form.checkValidity()) {
          event.preventDefault();
          event.stopPropagation();
        } else {
          showLoadingIndicator();
        }

        form.classList.add("was-validated");
      },
      false
    );
  });

  // Функция показа индикатора загрузки
  function showLoadingIndicator() {
    const submitButtons = document.querySelectorAll('button[type="submit"]');
    const overlay = document.createElement("div");
    overlay.id = "loading-overlay";
    overlay.style.cssText = `
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            background: rgba(255, 255, 255, 0.8);
            z-index: 9999;
            display: flex;
            justify-content: center;
            align-items: center;
            flex-direction: column;
        `;

    const spinner = document.createElement("div");
    spinner.className = "spinner-border text-primary";
    spinner.style.width = "3rem";
    spinner.style.height = "3rem";
    spinner.setAttribute("role", "status");

    const text = document.createElement("p");
    text.className = "mt-3";
    text.textContent = "Обработка запроса...";
    text.style.fontSize = "1.2rem";
    text.style.fontWeight = "500";

    overlay.appendChild(spinner);
    overlay.appendChild(text);
    document.body.appendChild(overlay);

    // Блокируем кнопку отправки
    submitButtons.forEach((button) => {
      button.innerHTML = `
                <span class="spinner-border spinner-border-sm me-2" role="status" aria-hidden="true"></span>
                Обработка...
            `;
      button.disabled = true;
    });
  }

  // Убираем индикатор загрузки при возврате на страницу
  if (performance.navigation.type === 1) {
    const overlay = document.getElementById("loading-overlay");
    if (overlay) overlay.remove();
  }
});
