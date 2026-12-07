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
    [data-testid="stImage"] img {
        border-radius: 12px;
        object-fit: cover;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
        transition: transform 0.2s ease;
    }
    [data-testid="stImage"] img:hover {
        transform: scale(1.01);
    }
    .hero-box {
        background: linear-gradient(135deg, #1e293b 0%, #0f172a 100%);
        padding: 2rem;
        border-radius: 16px;
        color: white;
        margin-bottom: 1.5rem;
        border: 1px solid rgba(255,255,255,0.1);
    }
    .hero-box h1 {
        color: #ffffff;
        margin-bottom: 0.5rem;
        font-size: 2.1rem;
    }
    .hero-box p {
        color: #cbd5e1;
        font-size: 1.05rem;
        margin-bottom: 0;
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
import urllib.parse

def make_svg(bg1, bg2, icon, label, sublabel="", w=600, h=360):
    svg = f'''<svg xmlns="http://w3.org" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
      <defs>
        <linearGradient id="g" x1="0%" y1="0%" x2="100%" y2="100%">
          <stop offset="0%" stop-color="{bg1}"/>
          <stop offset="100%" stop-color="{bg2}"/>
        </linearGradient>
      </defs>
      <rect width="100%" height="100%" fill="url(#g)" rx="16"/>
      <circle cx="{w*0.85}" cy="{h*0.2}" r="{h*0.45}" fill="#ffffff" fill-opacity="0.04"/>
      <circle cx="{w*0.15}" cy="{h*0.85}" r="{h*0.35}" fill="#ffffff" fill-opacity="0.03"/>
      <text x="50%" y="46%" dominant-baseline="middle" text-anchor="middle" font-size="{int(h*0.26)}" font-family="Segoe UI Emoji, Apple Color Emoji, sans-serif">{icon}</text>
      <text x="50%" y="74%" dominant-baseline="middle" text-anchor="middle" fill="#ffffff" font-size="{int(h*0.085)}" font-weight="700" font-family="system-ui, -apple-system, sans-serif">{label}</text>
      <text x="50%" y="86%" dominant-baseline="middle" text-anchor="middle" fill="#cbd5e1" font-size="{int(h*0.05)}" font-family="system-ui, -apple-system, sans-serif">{sublabel}</text>
    </svg>'''
    return "data:image/svg+xml;utf8," + urllib.parse.quote(svg)

IMAGES = {
    "banner": make_svg("#0f172a", "#1e3a8a", "🏋️‍♂️", "SPLITWEAVER", "Умный генератор тренировочных программ", w=1400, h=320),
    "sidebar": make_svg("#1e293b", "#0f172a", "⚡", "SPLITWEAVER", "Твой персональный тренер", w=600, h=340),
    "male": make_svg("#1e3a8a", "#2563eb", "🧔🏻‍♂️", "МУЖСКОЙ ПРОФИЛЬ", "Сила и гипертрофия"),
    "female": make_svg("#831843", "#db2777", "👩🏻", "ЖЕНСКИЙ ПРОФИЛЬ", "Тонус и рельеф"),
    "mass": make_svg("#7c2d12", "#ea580c", "💪", "НАБОР МАССЫ", "8–12 повторений • Прогрессия весов"),
    "cut": make_svg("#991b1b", "#dc2626", "🔥", "СУШКА И РЕЛЬЕФ", "12–15 повторений • Высокий темп"),
    "maintain": make_svg("#065f46", "#059669", "🌿", "ПОДДЕРЖАНИЕ ФОРМЫ", "Баланс нагрузки и здоровья"),
    "fullbody": make_svg("#312e81", "#4f46e5", "🧬", "FULL BODY", "Все группы мышц за 1 тренировку"),
    "upperlower": make_svg("#1e40af", "#0284c7", "⚖️", "UPPER / LOWER", "Чередование верха и низа тела"),
    "split": make_svg("#581c87", "#9333ea", "🎯", "КЛАССИЧЕСКИЙ СПЛИТ", "Прицельная работа на 1–2 группы"),
    "gym": make_svg("#1f2937", "#374151", "🏢", "ТРЕНАЖЕРНЫЙ ЗАЛ", "Штанги, гантели и блочные рамы", w=700, h=360),
    "home": make_svg("#0f766e", "#14b8a6", "🏠", "ДОМ ИЛИ КВАРТИРА", "Свой вес, турник, резинки и гантели", w=700, h=360)
}


defaults = {
    "gender": "Мужской",
    "goal": "mass",
    "fmt": "fullbody",
    "location": "Тренажерный зал"
}
for k, v in defaults.items():
    if k not in st.session_state:
        st.session_state[k] = v
with st.sidebar:
    st.image(IMAGES["sidebar"], use_container_width=True)
    st.title("🏋️ SplitWeaver")
    st.caption("Персональный генератор тренировочных сплитов и расчёта нагрузки.")
    st.divider()
    st.markdown("### Быстрая навигация")
    st.markdown("- [1. Параметры тела](#step-1)")
    st.markdown("- [2. Цель тренировок](#step-2)")
    st.markdown("- [3. Формат и график](#step-3)")
    st.markdown("- [4. Место и инвентарь](#step-4)")
    st.divider()
    st.info("💡 **Совет:** Меняйте программу каждые 6–8 недель для стабильного прогресса.")

st.image(IMAGES["banner"], use_container_width=True)
st.markdown("""
<div class="hero-box">
    <h1>Персональная программа тренировок на каждую группу мышц</h1>
    <p>Укажи свои антропометрические данные, выбери цель и доступный инвентарь — алгоритм подберёт упражнения, рассчитает калораж и соберёт готовый план.</p>
</div>
""", unsafe_allow_html=True)
# Шаг 1. Параметры тела
st.subheader("1. Твои параметры", anchor="step-1")
g_col1, g_col2, param_col = st.columns([1, 1, 2], gap="medium")

with g_col1:
    st.image(IMAGES["male"], use_container_width=True)
    is_m = st.session_state.gender == "Мужской"
    if st.button("👨 Мужской" + (" ✓" if is_m else ""), type="primary" if is_m else "secondary", use_container_width=True):
        st.session_state.gender = "Мужской"
        st.rerun()

with g_col2:
    st.image(IMAGES["female"], use_container_width=True)
    is_f = st.session_state.gender == "Женский"
    if st.button("👩 Женский" + (" ✓" if is_f else ""), type="primary" if is_f else "secondary", use_container_width=True):
        st.session_state.gender = "Женский"
        st.rerun()

with param_col:
    with st.container(border=True):
        st.markdown("**Антропометрия**")
        age = st.slider("Возраст (лет)", min_value=14, max_value=80, value=25)
        height = st.slider("Рост (см)", min_value=130, max_value=220, value=178)
        weight = st.slider("Вес (кг)", min_value=40, max_value=200, value=75)

st.divider()

# Шаг 2. Цель тренировок
st.subheader("2. Главная цель тренировок", anchor="step-2")
goal_cols = st.columns(3, gap="medium")
goals_data = [
    ("mass", "🔥 Набор мышечной массы", "Акцент на гипертрофию: 6–7 упражнений, 8–12 повторений, отдых до 2 минут.", IMAGES["mass"]),
    ("cut", "⚡ Сушка и рельеф", "Высокая плотность тренировки: 5–6 упражнений, 12–15 повторений, короткий отдых.", IMAGES["cut"]),
    ("maintain", "🌿 Поддержание формы", "Тонус и здоровье суставов: 4–5 базовых упражнений в комфортном темпе.", IMAGES["maintain"])
]

for col, (g_key, g_title, g_desc, g_img) in zip(goal_cols, goals_data):
    with col:
        with st.container(border=True):
            st.image(g_img, use_container_width=True)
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
    ("fullbody", "🧬 Full Body (Всё тело)", "Идеально для новичков и 2–4 тренировок в неделю. Все мышцы работают за одну сессию.", IMAGES["fullbody"]),
    ("upperlower", "⚖️ Upper / Lower (Верх / Низ)", "Оптимальный баланс нагрузки и восстановления при 3–5 тренировках в неделю.", IMAGES["upperlower"]),
    ("split", "🎯 Классический Сплит", "Глубокая прицельная проработка 1–2 мышечных групп за тренировку (4–7 дней).", IMAGES["split"])
]

for col, (f_key, f_title, f_desc, f_img) in zip(fmt_cols, fmts_data):
    with col:
        with st.container(border=True):
            st.image(f_img, use_container_width=True)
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
    ("Тренажерный зал", "Полный доступ к штангам, гантелям, блочным рамам и тренажёрам.", IMAGES["gym"]),
    ("Дом или квартира", "Адаптивная программа под собственный вес или домашний инвентарь.", IMAGES["home"])
]

for col, (l_title, l_desc, l_img) in zip(loc_cols, locs_data):
    with col:
        with st.container(border=True):
            st.image(l_img, use_container_width=True)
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
