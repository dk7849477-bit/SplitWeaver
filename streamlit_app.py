import streamlit as st
from exercises import EXERCISES_DB

st.set_page_config(page_title="SplitWeaver — Конструктор тренировок", page_icon="🏋️", layout="wide")

st.markdown("""
<style>
    .block-container { padding-top: 1.5rem; padding-bottom: 3rem; max-width: 1180px; }
    .main-banner-img {
        width: 100%; height: 210px; border-radius: 18px;
        background: linear-gradient(125deg, #090d16 0%, #1e3a8a 50%, #0284c7 100%);
        display: flex; flex-direction: column; align-items: center; justify-content: center;
        color: white; margin-bottom: 1.2rem; box-shadow: 0 12px 30px rgba(15, 23, 42, 0.25);
        text-align: center;
    }
    .main-banner-icon { font-size: 3.5rem; line-height: 1.1; margin-bottom: 0.4rem; }
    .main-banner-label { font-size: 1.7rem; font-weight: 800; letter-spacing: 2px; text-transform: uppercase; }
    .main-banner-sub { font-size: 0.95rem; color: #bae6fd; margin-top: 0.3rem; }
    .hero-box {
        background: linear-gradient(135deg, #1e293b 0%, #0f172a 100%);
        padding: 1.5rem 2rem; border-radius: 16px; color: white; margin-bottom: 1.5rem;
    }
    .hero-box h1 { color: #ffffff; margin-bottom: 0.4rem; font-size: 1.7rem; }
    .hero-box p { color: #cbd5e1; font-size: 1rem; margin-bottom: 0; }
    .visual-card {
        border-radius: 12px; padding: 1.3rem 1rem; text-align: center; color: white;
        margin-bottom: 0.8rem; box-shadow: 0 4px 14px rgba(0, 0, 0, 0.16);
    }
    .vc-icon { font-size: 2.5rem; line-height: 1.15; margin-bottom: 0.35rem; }
    .vc-title { font-weight: 700; font-size: 1rem; letter-spacing: 0.8px; text-transform: uppercase; }
    .vc-sub { font-size: 0.82rem; color: rgba(255, 255, 255, 0.88); margin-top: 0.2rem; }
    .ex-card {
        background-color: rgba(148, 163, 184, 0.08); border-left: 4px solid #ef4444;
        padding: 0.9rem 1.2rem; border-radius: 10px; margin-bottom: 0.65rem;
    }
    .ex-title { font-weight: 600; font-size: 1.05rem; margin-bottom: 0.25rem; }
    .ex-meta { font-size: 0.9rem; opacity: 0.88; }
</style>
""", unsafe_allow_html=True)

def render_card(bg1, bg2, icon, title, sub=""):
    st.markdown(f"""
    <div class="visual-card" style="background: linear-gradient(135deg, {bg1} 0%, {bg2} 100%);">
        <div class="vc-icon">{icon}</div>
        <div class="vc-title">{title}</div>
        <div class="vc-sub">{sub}</div>
    </div>
    """, unsafe_allow_html=True)
for k, v in {"quiz_started": False, "gender": "Мужской", "goal": "mass", "fmt": "fullbody", "location": "Тренажерный зал"}.items():
    if k not in st.session_state:
        st.session_state[k] = v

def pick_exercises(loc, eq_list, muscle, count):
    pool = EXERCISES_DB["gym"].get(muscle, []) if loc == "Тренажерный зал" else [
        ex for eq in eq_list for ex in EXERCISES_DB["home"].get(eq, {}).get(muscle, [])
    ]
    if not pool:
        pool = EXERCISES_DB["home"]["bodyweight"].get(muscle, [])
    unique_pool = list(dict.fromkeys(pool))
    return [unique_pool[i % len(unique_pool)] for i in range(count)]

with st.sidebar:
    render_card("#0f172a", "#1e3a8a", "⚡", "SPLITWEAVER", "Умный подбор тренировок")
    st.title("SplitWeaver")
    st.caption("Персональный генератор тренировочных сплитов.")
    st.divider()
    st.info("💡 **Совет:** Меняйте программу каждые 6–8 недель для стабильного прогресса.")

st.markdown("""
<div class="main-banner-img">
    <div class="main-banner-icon">🏋️‍♂️🔥</div>
    <div class="main-banner-label">SPLITWEAVER TRAINING</div>
    <div class="main-banner-sub">Твой персональный алгоритм построения тренировок</div>
</div>
<div class="hero-box">
    <h1>Персональная программа тренировок на каждую группу мышц</h1>
    <p>Укажи свои параметры, выбери цель, график и доступный инвентарь — алгоритм соберет сбалансированный план и подготовит файл для скачивания.</p>
</div>
""", unsafe_allow_html=True)

if not st.session_state.quiz_started:
    if st.button("🚀 Составь свою программу тренировок", key="start_quiz_btn", type="primary", use_container_width=True):
        st.session_state.quiz_started = True
        st.rerun()
if st.session_state.quiz_started:
    st.divider()
    st.subheader("1. Твои параметры")
    g_col1, g_col2, param_col = st.columns([1, 1, 2], gap="medium")

    with g_col1:
        with st.container(border=True):
            render_card("#1e3a8a", "#2563eb", "🧔🏻‍♂️", "Мужской профиль", "Сила и гипертрофия")
            is_m = st.session_state.gender == "Мужской"
            if st.button("👨 Мужской" + (" ✓" if is_m else ""), key="btn_gender_m", type="primary" if is_m else "secondary", use_container_width=True):
                st.session_state.gender = "Мужской"
                st.rerun()

    with g_col2:
        with st.container(border=True):
            render_card("#831843", "#db2777", "👩🏻", "Женский профиль", "Тонус и рельеф")
            is_f = st.session_state.gender == "Женский"
            if st.button("👩 Женский" + (" ✓" if is_f else ""), key="btn_gender_f", type="primary" if is_f else "secondary", use_container_width=True):
                st.session_state.gender = "Женский"
                st.rerun()

    with param_col:
        with st.container(border=True):
            st.markdown("**📊 Антропометрия**")
            age = st.slider("Возраст (лет)", 14, 80, 25, key="slider_age")
            height = st.slider("Рост (см)", 130, 220, 178, key="slider_height")
            weight = st.slider("Вес (кг)", 40, 200, 75, key="slider_weight")

    st.divider()
    st.subheader("2. Главная цель тренировок")
    goal_cols = st.columns(3, gap="medium")
    goals_data = [
        ("mass", "🔥 Набор мышечной массы", "6–7 упражнений, 8–12 повторений, отдых до 2 минут.", ("#7c2d12", "#ea580c", "💪", "Набор массы", "8–12 повторений")),
        ("cut", "⚡ Сушка и рельеф", "5–6 упражнений, 12–15 повторений, короткий отдых.", ("#991b1b", "#dc2626", "🔥", "Сушка и рельеф", "12–15 повторений")),
        ("maintain", "🌿 Поддержание формы", "4–5 базовых упражнений в комфортном темпе.", ("#065f46", "#059669", "🌿", "Поддержание формы", "Баланс и тонус"))
    ]
    for col, (g_key, g_title, g_desc, card_args) in zip(goal_cols, goals_data):
        with col:
            with st.container(border=True):
                render_card(*card_args)
                selected = st.session_state.goal == g_key
                if st.button(g_title + (" ✓" if selected else ""), key=f"btn_goal_{g_key}", type="primary" if selected else "secondary", use_container_width=True):
                    st.session_state.goal = g_key
                    st.rerun()
                st.caption(g_desc)

    st.divider()
    st.subheader("3. Формат и частота тренировок")
    fmt_cols = st.columns(3, gap="medium")
    fmts_data = [
        ("fullbody", "🧬 Full Body (Всё тело)", "Все мышцы работают за одну сессию (2–4 дня).", ("#312e81", "#4f46e5", "🧬", "Full Body", "Всё тело за тренировку")),
        ("upperlower", "⚖️ Upper / Lower (Верх / Низ)", "Чередование верха и низа тела (3–5 дней).", ("#1e40af", "#0284c7", "⚖️", "Upper / Lower", "Чередование верха и низа")),
        ("split", "🎯 Классический Сплит", "Прицельная проработка 1–2 групп мышц (4–7 дней).", ("#581c87", "#9333ea", "🎯", "Классический сплит", "1–2 группы за день"))
    ]
    for col, (f_key, f_title, f_desc, card_args) in zip(fmt_cols, fmts_data):
        with col:
            with st.container(border=True):
                render_card(*card_args)
                selected = st.session_state.fmt == f_key
                if st.button(f_title + (" ✓" if selected else ""), key=f"btn_fmt_{f_key}", type="primary" if selected else "secondary", use_container_width=True):
                    st.session_state.fmt = f_key
                    st.rerun()
                st.caption(f_desc)

    fmt_code = st.session_state.fmt
    with st.container(border=True):
        days_opts = [2, 3, 4] if fmt_code == "fullbody" else ([3, 4, 5] if fmt_code == "upperlower" else [4, 5, 6, 7])

        days = st.radio("📅 Сколько раз в неделю планируешь тренироваться?", days_opts, index=1 if fmt_code != "split" else 0, horizontal=True, key=f"radio_days_{fmt_code}")

    st.divider()
    st.subheader("4. Где будешь тренироваться?")
    loc_cols = st.columns(2, gap="medium")
    locs_data = [
        ("Тренажерный зал", "loc_gym", "Полный доступ к штангам, гантелям и тренажёрам.", ("#1f2937", "#374151", "🏢", "Тренажерный зал", "Штанги, гантели и тренажёры")),
        ("Дом или квартира", "loc_home", "Адаптивная программа под собственный вес или домашний инвентарь.", ("#0f766e", "#14b8a6", "🏠", "Дом или квартира", "Свой вес и домашний инвентарь"))
    ]
    for col, (l_title, l_key, l_desc, card_args) in zip(loc_cols, locs_data):
        with col:
            with st.container(border=True):
                render_card(*card_args)
                selected = st.session_state.location == l_title
                if st.button(("🏢 " if "зал" in l_title else "🏠 ") + l_title + (" ✓" if selected else ""), key=f"btn_{l_key}", type="primary" if selected else "secondary", use_container_width=True):
                    st.session_state.location = l_title
                    st.rerun()
                st.caption(l_desc)

    location_choice = st.session_state.location
    equipment = ["bodyweight"]
    if location_choice == "Дом или квартира":
        with st.container(border=True):
            st.markdown("**🎒 Выбери доступный домашний инвентарь:**")
            eq_map = {"Собственный вес": "bodyweight", "Гантели": "dumbbells", "Турник": "pullup", "Брусья": "dips", "Фитнес-резинки": "bands"}
            selected_labels = st.multiselect("Инвентарь:", list(eq_map.keys()), default=["Собственный вес", "Гантели"], label_visibility="collapsed", key="ms_equipment")
            equipment = [eq_map[lbl] for lbl in selected_labels] or ["bodyweight"]
    st.write("")
    if st.button("🚀 Сгенерировать персональную программу", key="btn_generate_plan", type="primary", use_container_width=True):
        if st.session_state.goal == "mass":
            sets_str, rest_str, target_count, goal_label, cal_mult, prot_mult = "4 подхода × 8–12 повторений", "90–120 сек", 7, "Набор мышечной массы", 35, 1.8
        elif st.session_state.goal == "cut":
            sets_str, rest_str, target_count, goal_label, cal_mult, prot_mult = "4 подхода × 12–15 повторений", "45–60 сек", 6, "Сушка и жиросжигание", 24, 2.0
        else:
            sets_str, rest_str, target_count, goal_label, cal_mult, prot_mult = "3 подхода × 12–15 повторений", "60–90 сек", 5, "Поддержание формы", 29, 1.5

        bmi = round(weight / ((height / 100) ** 2), 1)
        est_calories = int(weight * cal_mult * (1.05 if st.session_state.gender == "Мужской" else 0.95))
        est_protein = int(weight * prot_mult)

        schedule = []
        if fmt_code == "fullbody":
            muscles_order = ["legs", "chest", "back", "shoulders", "arms", "core", "legs"]
            for d in range(1, days + 1):
                day_exs = []
                for idx in range(target_count):
                    m = muscles_order[(idx + d - 1) % len(muscles_order)]
                    exs = pick_exercises(location_choice, equipment, m, d)
                    day_exs.append((exs[(d - 1) % len(exs)], sets_str, rest_str))
                schedule.append((f"День {d}: Full Body", day_exs))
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
        st.subheader("✅ Твоя программа SplitWeaver готова")
        m1, m2, m3, m4 = st.columns(4)
        m1.metric("Индекс массы тела (ИМТ)", f"{bmi}")
        m2.metric("Ориентир калорий", f"~{est_calories} ккал/день")
        m3.metric("Норма белка", f"~{est_protein} г/день")
        m4.metric("Тренировок в неделю", f"{days} дн.")

        summary = f"Цель: {goal_label} | Формат: {fmt_code.upper()} ({days} дн/нед) | Место: {location_choice}"
        st.info(f"**Параметры плана:** {summary}\n\n🔥 **Перед каждой тренировкой:** 5–7 минут лёгкого кардио и суставная разминка.")

        raw_lines = ["=== SPLITWEAVER: ПЕРСОНАЛЬНАЯ ПРОГРАММА ТРЕНИРОВОК ===", f"Профиль: {st.session_state.gender}, {age} лет, {height} см, {weight} кг (ИМТ: {bmi})", summary, "=" * 58, ""]
        tabs = st.tabs([title for title, _ in schedule])
        for tab, (title, exs) in zip(tabs, schedule):
            with tab:
                raw_lines.append(title)
                for i, (name, s, r) in enumerate(exs, 1):
                    st.markdown(f'<div class="ex-card"><div class="ex-title">{i}. {name}</div><div class="ex-meta">📊 <b>Объём:</b> {s} &nbsp;&nbsp;|&nbsp;&nbsp; ⏱ <b>Отдых:</b> {r}</div></div>', unsafe_allow_html=True)
                    raw_lines.append(f"  {i}. {name} — {s} (Отдых: {r})")
                raw_lines.append("")

        st.download_button("⬇ Скачать готовую программу (.txt)", data="\n".join(raw_lines), file_name="SplitWeaver_Program.txt", mime="text/plain", key="btn_download_txt", type="primary", use_container_width=True)
