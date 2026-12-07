import importlib

try:
    flask = importlib.import_module("flask")
except ModuleNotFoundError as exc:
    if exc.name == "flask":
        raise RuntimeError(
            "Flask is not installed in the active Python environment. "
            "Install it with: python -m pip install Flask"
        ) from exc
    raise
from exercises import EXERCISES_DB

app = flask.Flask(__name__)

def pick_exercises(location, equipment, muscle, count):
    pool = []
    if location == "gym":
        pool = EXERCISES_DB["gym"].get(muscle, [])
    else:
        for eq in equipment:
            pool.extend(EXERCISES_DB["home"].get(eq, {}).get(muscle, []))
        if not pool:
            pool = EXERCISES_DB["home"]["bodyweight"].get(muscle, [])

    unique_pool = list(dict.fromkeys(pool))
    return [unique_pool[i % len(unique_pool)] for i in range(count)]

@app.route("/")
def index():
    return flask.render_template("index.html")

@app.route("/api/generate", methods=["POST"])
def generate():
    data = flask.request.json
    goal = data.get("goal", "mass")
    fmt = data.get("format", "fullbody")
    days = int(data.get("days", 3))
    location = data.get("location", "gym")
    equipment = data.get("equipment", ["bodyweight"])

    if goal == "mass":
        sets_str, rest_str, target_count, goal_label = "4 подхода × 8–12 повторений", "90–120 сек", 7, "Набор мышечной массы"
    elif goal == "cut":
        sets_str, rest_str, target_count, goal_label = "4 подхода × 12–15 повторений", "45–60 сек", 6, "Сушка и жиросжигание"
    else:
        sets_str, rest_str, target_count, goal_label = "3 подхода × 12–15 повторений", "60–90 сек", 5, "Поддержание формы"

    schedule = []

    if fmt == "fullbody":
        muscles_order = ["legs", "chest", "back", "shoulders", "arms", "core", "legs"]
        for d in range(1, days + 1):
            day_exs = []
            for idx in range(target_count):
                m = muscles_order[(idx + d - 1) % len(muscles_order)]
                exs = pick_exercises(location, equipment, m, d)
                day_exs.append({"name": exs[(d - 1) % len(exs)], "sets": sets_str, "rest": rest_str})
            schedule.append({"title": f"День {d}: Full Body (Всё тело)", "exercises": day_exs})

    elif fmt == "upperlower":
        for d in range(1, days + 1):
            is_upper = (d % 2 == 1)
            day_exs = []
            if is_upper:
                title = f"День {d}: Верх тела (Грудь, Спина, Плечи, Руки)"
                groups = [("chest", 2), ("back", 2), ("shoulders", 1), ("arms", 2)]
            else:
                title = f"День {d}: Низ тела и Кор (Ноги, Ягодицы, Пресс)"
                groups = [("legs", 5), ("core", 2)]
            for m, cnt in groups:
                for ex in pick_exercises(location, equipment, m, cnt):
                    if len(day_exs) < target_count:
                        day_exs.append({"name": ex, "sets": sets_str, "rest": rest_str})
            schedule.append({"title": title, "exercises": day_exs})

    else:
        split_templates = [
            ("Грудь и Трицепс", [("chest", 4), ("arms", 3)]),
            ("Спина и Бицепс", [("back", 4), ("arms", 3)]),
            ("Ноги и Ягодицы", [("legs", 6), ("core", 1)]),
            ("Плечи и Пресс", [("shoulders", 5), ("core", 2)]),
            ("Верх тела (База)", [("chest", 2), ("back", 3), ("shoulders", 2)]),
            ("Руки и Дельты", [("arms", 4), ("shoulders", 3)]),
            ("Ноги и Кор", [("legs", 5), ("core", 2)])
        ]
        for d in range(days):
            t_name, groups = split_templates[d % len(split_templates)]
            day_exs = []
            for m, cnt in groups:
                for ex in pick_exercises(location, equipment, m, cnt):
                    if len(day_exs) < target_count:
                        day_exs.append({"name": ex, "sets": sets_str, "rest": rest_str})
            schedule.append({"title": f"День {d + 1}: {t_name}", "exercises": day_exs})

    loc_label = "Тренажерный зал" if location == "gym" else f"Дом ({', '.join(equipment)})"
    summary = f"Цель: {goal_label} | Формат: {fmt.upper()} ({days} дн/нед) | Место: {loc_label}"

    raw_lines = [
        "=== SPLITWEAVER: ПЕРСОНАЛЬНАЯ ПРОГРАММА ТРЕНИРОВОК ===",
        f"Профиль: {data.get('gender')}, {data.get('age')} лет, {data.get('height')} см, {data.get('weight')} кг",
        summary, "=" * 54, ""
    ]
    for day in schedule:
        raw_lines.append(day["title"])
        for i, ex in enumerate(day["exercises"], 1):
            raw_lines.append(f"  {i}. {ex['name']} — {ex['sets']} (Отдых: {ex['rest']})")
        raw_lines.append("")

    return flask.jsonify({"summary": summary, "schedule": schedule, "raw_text": "\n".join(raw_lines)})

if __name__ == "__main__":
    app.run(debug=True, port=5000)
