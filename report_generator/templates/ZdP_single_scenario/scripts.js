// lazy loader script copied/adapted from ZdP_scenarios_input_params
function showSelection(selectId) {
  const parent = document.getElementById(selectId).parentElement
  const same_level_sections = parent.querySelectorAll(".content-section");
  // Ukrycie wszystkich sekcji
  for (const section of same_level_sections) {
    if (section.parentElement === parent) {
      section.classList.remove("active");
      section.classList.add("d-none");
    }
  }

  // Ustawienie aktywnej sekcji
  const section = document.getElementById(selectId)
  section.classList.remove("d-none");
  section.classList.add("active");

  const plots = section.querySelectorAll('.js-plotly-plot');
  plots.forEach(plot => {
    Plotly.Plots.resize(plot);
  })
}

document.addEventListener("DOMContentLoaded", function () {
  const tabs = document.querySelectorAll('button[data-bs-toggle="tab"]');
  tabs.forEach(tab => {
    tab.addEventListener('shown.bs.tab', function (e) {
      const targetPane = document.querySelector(e.target.getAttribute('data-bs-target'));
      const plots = targetPane.querySelectorAll('.js-plotly-plot');
      plots.forEach(plot => {
        Plotly.Plots.resize(plot);
      });
    });
  });

  const links = document.querySelectorAll("a.section-link");
  const selects = document.querySelectorAll("select.section-link");

  selects.forEach(select => {
    select.addEventListener("change", function (e) {
      const targetId = this.value;
      showSelection(targetId);
    });
  });

  links.forEach(link => {
    link.addEventListener("click", function (e) {
      e.preventDefault();

      const same_level_links = this.parentElement.querySelectorAll(".section-link");

      // Usuwanie aktywności ze wszystkich linków
      same_level_links.forEach(l => l.classList.remove("active"));
      this.classList.add("active");

      const targetId = this.getAttribute("data-section");
      showSelection(targetId)
    });
  });

  const lazyElements = document.querySelectorAll(".lazy-load");

  const observer = new IntersectionObserver((entries, obs) => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        const el = entry.target;
        const url = el.dataset.url;

        fetch(url)
          .then(res => res.text())
          .then(html => {
            el.innerHTML = html;

            el.querySelectorAll('script').forEach(oldScript => {
              const newScript = document.createElement('script');
              if (oldScript.src) {
                newScript.src = oldScript.src;
                newScript.async = false;
              } else {
                newScript.textContent = oldScript.textContent;
              }
              document.body.appendChild(newScript);
              oldScript.remove();
            });

            const tabs = el.querySelectorAll('button[data-bs-toggle="tab"]');
            tabs.forEach(tab => {
              tab.addEventListener('shown.bs.tab', function (e) {
                const targetPane = document.querySelector(e.target.getAttribute('data-bs-target'));
                const plots = targetPane.querySelectorAll('.js-plotly-plot');
                plots.forEach(plot => {
                  Plotly.Plots.resize(plot);
                });
              });
            })

          })
          .catch(err => {
            el.innerHTML = `<div class="text-danger text-center p-3">❌ Błąd wczytywania treści</div>`;
            console.error("Błąd ładowania:", err);
          });

        obs.unobserve(el); // przestajemy obserwować po załadowaniu
      }
    });
  }, { rootMargin: "200px 0px" }); // ładuje ~200px przed wejściem w widok

  lazyElements.forEach(el => observer.observe(el));

});

