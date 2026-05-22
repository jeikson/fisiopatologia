#!/usr/bin/env python3
import html
import json
import re
from collections import defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parent
QUIZ_PATH = ROOT / "cuestionario_por_unidad.json"
HTML_PATH = ROOT / "index.html"


def build_quiz_section(unit, questions):
    rows = []
    for idx, item in enumerate(questions, start=1):
        pregunta = html.escape(item["pregunta"], quote=False)
        respuesta = html.escape(item["respuesta_correcta"], quote=False)
        rows.append(f"<tr><td>{idx}</td><td>{pregunta}</td><td>{respuesta}</td></tr>")

    return (
        '<div class="secc" style="border-left:3px solid var(--a2)" data-quiz-unit="'
        + unit
        + '"><div class="sech" onclick="tsec(this)"><span class="arrow">▶</span>'
        + '<span class="num">📝</span>Cuestionario '
        + unit
        + '</div><div class="secb"><div class="stitle purple">📝 Preguntas y respuestas correctas</div>'
        + '<div class="cbody"><div class="tbl"><table><tr><th>#</th><th>Pregunta</th>'
        + "<th>Respuesta correcta</th></tr>"
        + "".join(rows)
        + "</table></div></div></div></div>"
    )


def main():
    data = json.loads(QUIZ_PATH.read_text(encoding="utf-8"))
    by_unit = defaultdict(list)
    for item in data:
        by_unit[item["unidad"]].append(item)

    text = HTML_PATH.read_text(encoding="utf-8")

    # Idempotency: remove previously injected per-unit quiz sections.
    text = re.sub(
        r'<div class="secc" style="border-left:3px solid var\(--a2\)" data-quiz-unit="U\d+">.*?</table></div></div></div></div>',
        "",
        text,
        flags=re.DOTALL,
    )

    inserted = []
    for unit_number in range(1, 12):
        unit = f"U{unit_number}"
        questions = by_unit.get(unit)
        if not questions:
            continue

        marker = f'<span style="font-size:10px;color:var(--t2)">{unit}/13</span>'
        marker_index = text.find(marker)
        if marker_index == -1:
            raise RuntimeError(f"No se encontró el marcador {unit}/13 en index.html")

        insert_at = text.rfind('<div class="pwrap"', 0, marker_index)
        if insert_at == -1:
            raise RuntimeError(f"No se encontró el contenedor de progreso para {unit}")

        quiz_html = build_quiz_section(unit, questions)
        text = text[:insert_at] + quiz_html + text[insert_at:]
        inserted.append(unit)

    HTML_PATH.write_text(text, encoding="utf-8")
    print(f"Inserted quizzes for {', '.join(inserted)} ({len(data)} questions).")


if __name__ == "__main__":
    main()
