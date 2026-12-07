import streamlit as st
from exercises import EXERCISES_DB

st.set_page_config(page_title="SplitWeaver — Конструктор тренировок", page_icon="🏋️", layout="wide")

# --- СЛОВАРЬ КАРТИНОК (можете заменить ссылки на пути вроде "images/mass.jpg") ---
IMAGES = {
    "banner": "https://unsplash.com",
    "sidebar": "https://unsplash.com",
    "male": "https://unsplash.com",
    "female": "https://unsplash.com",
    "mass": "https://unsplash.com",
    "cut": "https://unsplash.com",
    "maintain": "https://unsplash.com",
    "fullbody": "https://unsplash.com",
    "upperlower": "https://unsplash.com",
    "split": "https://unsplash.com",
    "gym": "https://unsplash.com",
    "home": "https://unsplash.com"
}

if "quiz_started" not in st.session_state:
    st.session_state.quiz_started = False
if "gender" not in st.session_state:
    st.session_state.gender = "Мужской"
if "goal" not in st.session_state:
    st.session_state.goal = "mass"
if "fmt" not in st.session_state:
    st.session_state.fmt = "fullbody"
if "location" not in st.session_state:
    st.session_state.location = "Тренажерный зал"

# Левая панель навигации
with st.sidebar:
    st.image(IMAGES["sidebar"], use_container_width=True)
    st.title("SplitWeaver")
    st.caption("Умный подбор тренировок")
    st.divider()
    st.markdown("**Навигация по странице**")
    st.markdown("1. [Конструктор программы](#konstruktor-programmy)")

# Главный экран
st.image(IMAGES["banner"], use_container_width=True)
st.header("Персональная программа тренировок на каждую группу мышц", anchor="konstruktor-programmy")
st.write("Укажи свои параметры, выбери цель, график и доступный инвентарь — алгоритм соберет сбалансированный план и подготовит файл для скачивания.")

if st.button("Составь свою программу тренировок", type="primary"):
    st.session_state.quiz_started = True

if st.session_state.quiz_started:
    st.divider()
    
    # Шаг 1. Параметры тела
    st.subheader("1. Твои параметры")
    g_col1, g_col2, _ = st.columns([1, 1, 2])
    with g_col1:
        st.image(IMAGES["male"], use_container_width=True)
        if st.button("Мужской", type="primary" if st.session_state.gender == "Мужской" else "secondary", use_container_width=True):
            st.session_state.gender = "Мужской"
            st.rerun()
    with g_col2:
        st.image(IMAGES["female"], use_container_width=True)
        if st.button("Женский", type="primary" if st.session_state.gender == "Женский" else "secondary", use_container_width=True):
            st.session_state.gender = "Женский"
            st.rerun()

    st.write("")
    col1, col2, col3 = st.columns(3)
    with col1:
        age = st.number_input("Возраст (лет)", min_value=14, max_value=90, value=25)
    with col2:
        height = st.number_input("Рост (см)", min_value=120, max_value=230, value=178)
    with col3:
        weight = st.number_input("Вес (кг)", min_value=35, max_value=250, value=75)

    st.divider()

    # Шаг 2. Цель тренировок
    st.subheader("2. Главная цель тренировок")
    goal_cols = st.columns(3)
    goals_data = [
        ("mass", "Набор мышечной массы", "6–7 упражнений, 8–12 повторений", IMAGES["mass"]),
        ("cut", "Сушка и похудение", "5–6 упражнений, 12–15 повторений", IMAGES["cut"]),
        ("maintain", "Поддержание формы", "4–5 упражнений, тонус и здоровье", IMAGES["maintain"])
    ]
    for col, (g_key, g_title, g_desc, g_img) in zip(goal_cols, goals_data):
        with col:
            st.image(g_img, use_container_width=True)
            st.caption(g_desc)
            if st.button(g_title, key=f"btn_{g_key}", type="primary" if st.session_state.goal == g_key else "secondary", use_container_width=True):
                st.session_state.goal = g_key
                st.rerun()

    st.divider()

    # Шаг 3. Формат и количество дней
    st.subheader("3. Формат и частота тренировок")
    fmt_cols = st.columns(3)
    fmts_data = [
        ("fullbody", "Full Body (Всё тело)", "Проработка всех групп мышц за одну тренировку", IMAGES["fullbody"]),
        ("upperlower", "Upper / Lower (Верх / Низ)", "Чередование верха и низа тела", IMAGES["upperlower"]),
        ("split", "Классический Сплит", "Прицельная проработка 1–2 групп мышц", IMAGES["split"])
    ]
    for col, (f_key, f_title, f_desc, f_img) in zip(fmt_cols, fmts_data):
        with col:
            st.image(f_img, use_container_width=True)
            st.caption(f_desc)
            if st.button(f_title, key=f"btn_{f_key}", type="primary" if st.session_state.fmt == f_key else "secondary", use_container_width=True):
                st.session_state.fmt = f_key
                st.rerun()

    fmt_code = st.session_state.fmt
    if fmt_code == "fullbody":
        days = st.radio("Сколько раз в неделю тренируемся?", [2, 3, 4], index=1, horizontal=True)
    elif fmt_code == "upperlower":
        days = st.radio("Сколько раз в неделю тренируемся?", [3, 4, 5], index=1, horizontal=True)
    else:
        days = st.radio("Сколько раз в неделю тренируемся?", [4, 5, 6, 7], index=0, horizontal=True)
    st.divider()

    # Шаг 4. Место и инвентарь
    st.subheader("4. Где будешь тренироваться?")
    loc_cols = st.columns(2)
    locs_data = [
        ("Тренажерный зал", "Штанги, гантели и профессиональные тренажеры", IMAGES["gym"]),
        ("Дом или квартира", "Тренировки со своим весом или домашним инвентарем", IMAGES["home"])
    ]
    for col, (l_title, l_desc, l_img) in zip(loc_cols, locs_data):
        with col:
            st.image(l_img, use_container_width=True)
            st.caption(l_desc)
            if st.button(l_title, key=f"btn_{l_title}", type="primary" if st.session_state.location == l_title else "secondary", use_container_width=True):
                st.session_state.location = l_title
                st.rerun()

    location_choice = st.session_state.location
    equipment = ["bodyweight"]
    if location_choice == "Дом или квартира":
        st.markdown("**Выбери доступный инвентарь:**")
        eq_map = {
            "Собственный вес": "bodyweight",
            "Гантели": "dumbbells",
            "Турник": "pullup",
            "Брусья": "dips",
            "Фитнес-резинки": "bands"
        }
        selected_labels = st.multiselect("Инвентарь:", list(eq_map.keys()), default=["Собственный вес"], label_visibility="collapsed")
        equipment = [eq_map[lbl] for lbl in selected_labels] or ["bodyweight"]

    # Функция подбора упражнений
    def pick_exercises(loc, eq_list, muscle, count):
        pool = []
        if loc == "Тренажерный зал":
            pool = EXERCISES_DB["gym"].get(muscle, [])
        else:
            for eq in eq_list:
                pool.extend(EXERCISES_DB["home"].get(eq, {}).get(muscle, []))
            if not pool:
                pool = EXERCISES_DB["home"]["bodyweight"].get(muscle, [])
        unique_pool = list(dict.fromkeys(pool))
        return [unique_pool[i % len(unique_pool)] for i in range(count)]

    st.write("")

    # Кнопка генерации
    if st.button("Создать свою программу тренировок", type="primary", use_container_width=True):
        if st.session_state.goal == "mass":
            sets_str, rest_str, target_count, goal_label = "4 подхода × 8–12 повторений", "90–120 сек", 7, "Набор мышечной массы"
        elif st.session_state.goal == "cut":
            sets_str, rest_str, target_count, goal_label = "4 подхода × 12–15 повторений", "45–60 сек", 6, "Сушка и жиросжигание"
        else:
            sets_str, rest_str, target_count, goal_label = "3 подхода × 12–15 повторений", "60–90 сек", 5, "Поддержание формы"

        schedule = []
        if fmt_code == "fullbody":
            muscles_order = ["legs", "chest", "back", "shoulders", "arms", "core", "legs"]
            for d in range(1, days + 1):
                day_exs = []
                for idx in range(target_count):
                    m = muscles_order[(idx + d - 1) % len(muscles_order)]
                    exs = pick_exercises(location_choice, equipment, m, d)
                    day_exs.append((exs[(d - 1) % len(exs)], sets_str, rest_str))
                schedule.append((f"День {d}: Full Body (Всё тело)", day_exs))
        elif fmt_code == "upperlower":
            for d in range(1, days + 1):
                is_upper = (d % 2 == 1)
                day_exs = []
                title = f"День {d}: Верх тела" if is_upper else f"День {d}: Низ тела и Кор"
                groups = [("chest", 2), ("back", 2), ("shoulders", 1), ("arms", 2)] if is_upper else [("legs", 5), ("core", 2)]
                for m, cnt in groups:
                    for ex in pick_exercises(location_choice, equipment, m, cnt):
                        if len(day_exs) < target_count:
                            day_exs.append((ex, sets_str, rest_str))
                schedule.append((title, day_exs))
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
                    for ex in pick_exercises(location_choice, equipment, m, cnt):
                        if len(day_exs) < target_count:
                            day_exs.append((ex, sets_str, rest_str))
                schedule.append((f"День {d + 1}: {t_name}", day_exs))

        st.divider()
        st.subheader("Твоя программа SplitWeaver готова")
        summary = f"Цель: {goal_label} | Формат: {fmt_code.upper()} ({days} дн/нед) | Место: {location_choice}"
        st.info(summary)

        raw_lines = [
            "=== SPLITWEAVER: ПЕРСОНАЛЬНАЯ ПРОГРАММА ТРЕНИРОВОК ===",
            f"Профиль: {st.session_state.gender}, {age} лет, {height} см, {weight} кг",
            summary, "=" * 54, ""
        ]

        for title, exs in schedule:
            with st.expander(title, expanded=True):
                raw_lines.append(title)
                for i, (name, s, r) in enumerate(exs, 1):
                    st.write(f"**{i}. {name}** — {s} *(Отдых: {r})*")
                    raw_lines.append(f"  {i}. {name} — {s} (Отдых: {r})")
                raw_lines.append("")

        st.download_button(
            label="⬇ Скачать программу (.txt)",
            data="\n".join(raw_lines),
            file_name="SplitWeaver_Program.txt",
            mime="text/plain",
            type="primary"
        )
