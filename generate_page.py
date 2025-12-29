from pathlib import Path

OUT_DIR = Path("output")
OUT_DIR.mkdir(exist_ok=True)

org_title = "Университет «Синергия»"
page_title = f"{org_title} — практическая подготовка"

template = """<!doctype html>
<html lang="ru">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width,initial-scale=1" />
  <title>__PAGE_TITLE__</title>
  <link rel="stylesheet" href="styles.css" />
</head>
<body>
  <main class="card">
    <h1>Наименование организации на базе, которой Вы проходите практическую подготовку</h1>
    <h2>__ORG_TITLE__</h2>

    <section>
      <h3>Описание организации</h3>
      <p>
        Университет «Синергия» — образовательная организация, реализующая программы высшего образования,
        среднего профессионального образования, дополнительного профессионального образования, а также
        корпоративное обучение. Обучение может проходить в очном и дистанционном форматах.
      </p>
    </section>

    <section>
      <h3>Основные направления деятельности</h3>
      <ul>
        <li>Высшее образование (бакалавриат, магистратура)</li>
        <li>Среднее профессиональное образование (колледж)</li>
        <li>Дополнительное профессиональное образование и курсы</li>
        <li>Корпоративное обучение и бизнес-образование</li>
        <li>Онлайн-обучение и дистанционные программы</li>
      </ul>
    </section>

    <section>
      <h3>Шрифты (фирменный + 5 вариантов)</h3>
      <p class="hint">
        Базовый шрифт задан как «TTNorms» (если установлен в системе). Ниже — 5 альтернативных шрифтов,
        подключенных через Google Fonts. Нажмите кнопку, чтобы переключить шрифт страницы.
      </p>

      <div class="fonts">
        <button data-font="TTNorms">TTNorms (если установлен)</button>
        <button data-font="Inter">Inter</button>
        <button data-font="Montserrat">Montserrat</button>
        <button data-font="Roboto">Roboto</button>
        <button data-font="Open Sans">Open Sans</button>
        <button data-font="PT Sans">PT Sans</button>
      </div>

      <p class="note">
        Если фирменный шрифт недоступен, браузер автоматически использует запасные варианты (fallback),
        заданные в CSS.
      </p>
    </section>

    <footer>
      <small>Страница сгенерирована скриптом <code>generate_page.py</code></small>
    </footer>
  </main>

  <script>
    const root = document.documentElement;
    document.querySelectorAll("button[data-font]").forEach(btn => {
      btn.addEventListener("click", () => {
        root.style.setProperty("--brand-font", btn.dataset.font);
      });
    });
  </script>
</body>
</html>
"""

html = template.replace("__PAGE_TITLE__", page_title).replace("__ORG_TITLE__", org_title)

css = """/* Базовый (фирменный) шрифт — если установлен локально */
:root{
  --brand-font: TTNorms;
}

/* 5 дополнительных вариантов шрифта (Google Fonts) */
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600&display=swap');
@import url('https://fonts.googleapis.com/css2?family=Montserrat:wght@300;400;600&display=swap');
@import url('https://fonts.googleapis.com/css2?family=Roboto:wght@300;400;700&display=swap');
@import url('https://fonts.googleapis.com/css2?family=Open+Sans:wght@300;400;600&display=swap');
@import url('https://fonts.googleapis.com/css2?family=PT+Sans:wght@400;700&display=swap');

*{ box-sizing:border-box; }

body{
  margin:0;
  padding:24px;
  font-family: var(--brand-font), Arial, sans-serif;
  background:#f6f7fb;
  color:#111;
}

.card{
  max-width:900px;
  margin:0 auto;
  background:#fff;
  border-radius:16px;
  padding:24px;
  box-shadow:0 10px 30px rgba(0,0,0,.08);
}

h1{ font-size:20px; margin:0 0 12px; }
h2{ font-size:28px; margin:0 0 16px; }
h3{ margin:20px 0 8px; }

p, li{ line-height:1.6; }

.hint{ color:#555; margin:0 0 12px; }
.note{ color:#666; margin:12px 0 0; font-size:14px; }

.fonts{
  display:flex;
  flex-wrap:wrap;
  gap:10px;
  margin:10px 0 0;
}

button{
  border:1px solid #ddd;
  background:#fff;
  padding:10px 12px;
  border-radius:10px;
  cursor:pointer;
}

button:hover{ background:#f2f2f2; }

code{
  background:#f1f1f1;
  padding:2px 6px;
  border-radius:6px;
}
"""

(OUT_DIR / "index.html").write_text(html, encoding="utf-8")
(OUT_DIR / "styles.css").write_text(css, encoding="utf-8")
print("Готово: output/index.html и output/styles.css")
