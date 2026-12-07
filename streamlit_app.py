import streamlit as st
from exercises import EXERCISES_DB

st.set_page_config(
    page_title="SplitWeaver — Умный конструктор тренировок",
    page_icon="🏋️",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
    .block-container {
        padding-top: 1.5rem;
        padding-bottom: 3rem;
    }
    .main-banner-img {
        width: 100%;
        height: 240px;
        border-radius: 16px;
        background: linear-gradient(120deg, #0f172a 0%, #1d4ed8 55%, #0ea5e9 100%);
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        color: white;
        margin-bottom: 1.2rem;
        box-shadow: 0 10px 25px rgba(15, 23, 42, 0.25);
        border: 1px solid rgba(255,255,255,0.15);
        text-align: center;
    }
    .main-banner-icon {
        font-size: 4rem;
        line-height: 1.1;
        margin-bottom: 0.4rem;
    }
    .main-banner-label {
        font-size: 1.6rem;
        font-weight: 800;
        letter-spacing: 2px;
        text-transform: uppercase;
    }
    .main-banner-sub {
        font-size: 0.95rem;
        color: #e2e8f0;
        margin-top: 0.25rem;
    }
    .hero-box {
        background: linear-gradient(135deg, #1e293b 0%, #0f172a 100%);
        padding: 1.8rem 2rem;
        border-radius: 16px;
        color: white;
        margin-bottom: 1.5rem;
        border: 1px solid rgba(255,255,255,0.1);
    }
    .hero-box h1 {
        color: #ffffff;
        margin-bottom: 0.5rem;
        font-size: 1.9rem;
    }
    .hero-box p {
        color: #cbd5e1;
        font-size: 1.05rem;
        margin-bottom: 0;
    }
    .visual-card {
        border-radius: 12px;
        padding: 1.4rem 1rem;
        text-align: center;
        color: white;
        margin-bottom: 0.75rem;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
        transition: transform 0.2s ease;
    }
    .visual-card:hover {
        transform: translateY(-2px);
    }
    .vc-icon {
        font-size: 2.8rem;
        line-height: 1.2;
        margin-bottom: 0.4rem;
    }
    .vc-title {
        font-weight: 700;
        font-size: 1.05rem;
        letter-spacing: 0.5px;
        text-transform: uppercase;
    }
    .vc-sub {
        font-size: 0.82rem;
        color: rgba(255, 255, 255, 0.85);
        margin-top: 0.2rem;
    }
    .ex-card {
        background-color: rgba(128, 128, 128, 0.08);
        border-left: 4px solid #ff4b4b;
        padding: 0.85rem 1.1rem;
        border-radius: 8px;
        margin-bottom: 0.6rem;
    }
    .ex-title {
        font-weight: 600;
        font-size: 1.05rem;
        margin-bottom: 0.2rem;
    }
    .ex-meta {
        font-size: 0.9rem;
        opacity: 0.85;
    }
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
defaults = {
    "quiz_started": False,
    "gender": "Мужской",
    "goal": "mass",
    "fmt": "fullbody",
    "location": "Тренажерный зал"
}
for k, v in defaults.items():
    if k not in st.session_state:
        st.session_state[k] = v

# Боковая панель с пунктом «Навигация по странице»
with st.sidebar:
    render_card("#1e293b", "#0f172a", "⚡", "SPLITWEAVER", "Умный подбор тренировок")
    st.title("SplitWeaver")
    st.caption("Персональный генератор тренировочных сплитов.")
    st.divider()
    st.markdown("**Навигация по странице**")
    st.markdown("1. [Конструктор программы](#konstruktor-programmy)")
    st.divider()
    st.info("💡 **Совет:** Меняйте программу каждые 6–8 недель для стабильного прогресса.")

# Главный экран: большая картинка-баннер, описание и кнопка запуска теста
st.markdown("""
<div class="main-banner-img">
    <div class="main-banner-icon">🏋️‍♂️🔥</div>
    <div class="main-banner-label">SPLITWEAVER TRAINING</div>
    <div class="main-banner-sub">Твой персональный алгоритм построения тренировок</div>
</div>

<div class="hero-box" id="konstruktor-programmy">
    <h1>Персональная программа тренировок на каждую группу мышц</h1>
    <p>Укажи свои параметры, выбери цель, график и доступный инвентарь — алгоритм соберет сбалансированный план и подготовит файл для скачивания.</p>
</div>
""", unsafe_allow_html=True)

if not st.session_state.quiz_started:
    if st.button("🚀 Составь свою программу тренировок", type="primary", use_container_width=True):
        st.session_state.quiz_started = True
        st.rerun()
if st.session_state.quiz_started:
    st.divider()

    # Шаг 1. Параметры тела
    st.subheader("1. Твои параметры", anchor="step-1")
    g_col1, g_col2, param_col = st.columns([1, 1, 2], gap="medium")

    with g_col1:
        with st.container(border=True):
            render_card("#1e3a8a", "#2563eb", "🧔🏻‍♂️", "Мужской профиль", "Сила и гипертрофия")
            is_m = st.session_state.gender == "Мужской"
            if st.button("👨 Мужской" + (" ✓" if is_m else ""), type="primary" if is_m else "secondary", use_container_width=True):
                st.session_state.gender = "Мужской"
                st.rerun()

    with g_col2:
        with st.container(border=True):
            render_card("#831843", "#db2777", "👩🏻", "Женский профиль", "Тонус и рельеф")
            is_f = st.session_state.gender == "Женский"
            if st.button("👩 Женский" + (" ✓" if is_f else ""), type="primary" if is_f else "secondary", use_container_width=True):
                st.session_state.gender = "Женский"
                st.rerun()

    with param_col:
        with st.container(border=True):
            st.markdown("**📊 Антропометрия**")
            age = st.slider("Возраст (лет)", min_value=14, max_value=80, value=25)
            height = st.slider("Рост (см)", min_value=130, max_value=220, value=178)
            weight = st.slider("Вес (кг)", min_value=40, max_value=200, value=75)

    st.divider()

    # Шаг 2. Цель тренировок
    st.subheader("2. Главная цель тренировок", anchor="step-2")
    goal_cols = st.columns(3, gap="medium")
    goals_data = [
        ("mass", "🔥 Набор мышечной массы", "Акцент на гипертрофию: 6–7 упражнений, 8–12 повторений, отдых до 2 минут.", ("#7c2d12", "#ea580c", "💪", "Набор массы", "8–12 повторений")),
        ("cut", "⚡ Сушка и рельеф", "Высокая плотность тренировки: 5–6 упражнений, 12–15 повторений, короткий отдых.", ("#991b1b", "#dc2626", "🔥", "Сушка и рельеф", "12–15 повторений")),
        ("maintain", "🌿 Поддержание формы", "Тонус и здоровье суставов: 4–5 базовых упражнений в комфортном темпе.", ("#065f46", "#059669", "🌿", "Поддержание формы", "Баланс и тонус"))
    ]

    for col, (g_key, g_title, g_desc, card_args) in zip(goal_cols, goals_data):
        with col:
            with st.container(border=True):
                render_card(*card_args)
                selected = st.session_state.goal == g_key
                if st.button(g_title + (" ✓" if selected else ""), key=f"btn_{g_key}", type="primary" if selected else "secondary", use_container_width=True):
                    st.session_state.goal = g_key
                    st.rerun()
                st.caption(g_desc)

    st.divider()

    # Шаг 3. Формат и частота
    st.subheader("3. Формат и частота тренировок", anchor="step-3")
    fmt_cols = st.columns(3, gap="medium")
    fmts_data = [
        ("fullbody", "🧬 Full Body (Всё тело)", "Идеально для новичков и 2–4 тренировок в неделю. Все мышцы работают за одну сессию.", ("#312e81", "#4f46e5", "🧬", "Full Body", "Всё тело за тренировку")),
        ("upperlower", "⚖️ Upper / Lower (Верх / Низ)", "Оптимальный баланс нагрузки и восстановления при 3–5 тренировках в неделю.", ("#1e40af", "#0284c7", "⚖️", "Upper / Lower", "Чередование верха и низа")),
        ("split", "🎯 Классический Сплит", "Глубокая прицельная проработка 1–2 мышечных групп за тренировку (4–7 дней).", ("#581c87", "#9333ea", "🎯", "Классический сплит", "1–2 группы за день"))
    ]

    for col, (f_key, f_title, f_desc, card_args) in zip(fmt_cols, fmts_data):
        with col:
            with st.container(border=True):
                render_card(*card_args)
                selected = st.session_state.fmt == f_key
                if st.button(f_title + (" ✓" if selected else ""), key=f"btn_{f_key}", type="primary" if selected else "secondary", use_container_width=True):
                    st.session_state.fmt = f_key
                    st.rerun()
                st.caption(f_desc)

    fmt_code = st.session_state.fmt
    with st.container(border=True):
        if fmt_code == "fullbody":
            days = st.radio("📅 Сколько раз в неделю планируешь тренироваться?", [2, 3, 4], index=1, horizontal=True)
        elif fmt_code == "upperlower":
            days = st.radio("📅 Сколько раз в неделю планируешь тренироваться?", [3, 4, 5], index=1, horizontal=True)
        else:
            days = st.radio("📅 Сколько раз в неделю планируешь тренироваться?", [4, 5, 6, 7], index=0, horizontal=True)

    st.divider()

    # Шаг 4. Место и инвентарь
    st.subheader("4. Где будешь тренироваться?", anchor="step-4")
    loc_cols = st.columns(2, gap="medium")
    locs_data = [
        ("Тренажерный зал", "Полный доступ к штангам, гантелям, блочным рамам и тренажёрам.", ("#1f2937", "#374151", "🏢", "Тренажерный зал", "Штанги, гантели и тренажёры")),
        ("Дом или квартира", "Адаптивная программа под собственный вес или домашний инвентарь.", ("#0f766e", "#14b8a6", "🏠", "Дом или квартира", "Свой вес и домашний инвентарь"))
    ]

    for col, (l_title, l_desc, card_args) in zip(loc_cols, locs_data):
        with col:
            with st.container(border=True):
                render_card(*card_args)
                selected = st.session_state.location == l_title
                if st.button(("🏢 " if "зал" in l_title else "🏠 ") + l_title + (" ✓" if selected else ""), key=f"btn_{l_title}", type="primary" if selected else "secondary", use_container_width=True):
                    st.session_state.location = l_title
                    st.rerun()
                st.caption(l_desc)

    location_choice = st.session_state.location
    equipment = ["bodyweight"]
    if location_choice == "Дом или квартира":
        with st.container(border=True):
            st.markdown("**🎒 Выбери доступный домашний инвентарь:**")
            eq_map = {
                "Собственный вес": "bodyweight",
                "Гантели": "dumbbells",
                "Турник": "pullup",
                "Брусья": "dips",
                "Фитнес-резинки": "bands"
            }
            selected_labels = st.multiselect(
                "Инвентарь:",
                list(eq_map.keys()),
                default=["Собственный вес", "Гантели"],
                label_visibility="collapsed"
            )
            equipment = [eq_map[lbl] for lbl in selected_labels] or ["bodyweight"]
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

    if st.button("🚀 Сгенерировать персональную программу", type="primary", use_container_width=True):
        if st.session_state.goal == "mass":
            sets_str, rest_str, target_count, goal_label = "4 подхода × 8–12 повторений", "90–120 сек", 7, "Набор мышечной массы"
            cal_mult, prot_mult = 35, 1.8
        elif st.session_state.goal == "cut":
            sets_str, rest_str, target_count, goal_label = "4 подхода × 12–15 повторений", "45–60 сек", 6, "Сушка и жиросжигание"
            cal_mult, prot_mult = 24, 2.0
        else:
            sets_str, rest_str, target_count, goal_label = "3 подхода × 12–15 повторений", "60–90 сек", 5, "Поддержание формы"
            cal_mult, prot_mult = 29, 1.5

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

        raw_lines = [
            "=== SPLITWEAVER: ПЕРСОНАЛЬНАЯ ПРОГРАММА ТРЕНИРОВОК ===",
            f"Профиль: {st.session_state.gender}, {age} лет, {height} см, {weight} кг (ИМТ: {bmi})",
            f"Питание (ориентир): ~{est_calories} ккал/день, белок ~{est_protein} г/день",
            summary, "=" * 58, ""
        ]

        tabs = st.tabs([title for title, _ in schedule])
        for tab, (title, exs) in zip(tabs, schedule):
            with tab:
                raw_lines.append(title)
                for i, (name, s, r) in enumerate(exs, 1):
                    st.markdown(f"""
                    <div class="ex-card">
                        <div class="ex-title">{i}. {name}</div>
                        <div class="ex-meta">📊 <b>Объём:</b> {s} &nbsp;&nbsp;|&nbsp;&nbsp; ⏱ <b>Отдых:</b> {r}</div>
                    </div>
                    """, unsafe_allow_html=True)
                    raw_lines.append(f"  {i}. {name} — {s} (Отдых: {r})")
                raw_lines.append("")

        st.write("")
        st.download_button(
            label="⬇ Скачать готовую программу (.txt)",
            data="\n".join(raw_lines),
            file_name="SplitWeaver_Program.txt",
            mime="text/plain",
            type="primary",
            use_container_width=True
        )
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
