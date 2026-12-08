import streamlit as st
import pandas as pd
from urllib.parse import quote_plus
from exercises import EXERCISES_DB

st.set_page_config(page_title="SplitWeaver — База знаний и Конструктор", page_icon="🏋️", layout="wide")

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
        padding: 0.9rem 1.2rem; border-radius: 10px; margin-bottom: 0.35rem;
    }
    .ex-title { font-weight: 600; font-size: 1.05rem; margin-bottom: 0.25rem; }
    .ex-meta { font-size: 0.9rem; opacity: 0.88; }
    .muscle-banner {
        border-radius: 14px; padding: 1.4rem; color: white; margin-bottom: 1rem;
        box-shadow: 0 6px 20px rgba(0,0,0,0.15);
    }
    .muscle-banner h3 { margin: 0 0 0.3rem 0; color: white; font-size: 1.4rem; }
    .muscle-banner p { margin: 0; opacity: 0.9; font-size: 0.95rem; }
    .nav-link {
        display: block; padding: 0.45rem 0.75rem; margin-bottom: 0.3rem;
        border-radius: 8px; text-decoration: none; color: inherit;
        background: rgba(148, 163, 184, 0.1); font-size: 0.92rem; font-weight: 500;
    }
    .nav-link:hover { background: rgba(59, 130, 246, 0.2); }
</style>
""", unsafe_allow_html=True)

# Словарь с видео/фото и подсказками по технике.
# Ключ должен точно совпадать с названием упражнения из EXERCISES_DB.
EXERCISE_MEDIA = {
    "Жим штанги лёжа": {
        "video": "https://youtube.com",
        "tip": "Сведите лопатки, прижмите таз к скамье и опускайте гриф к нижней части груди."
    },
    "Французский жим с гантелью": {
        "video": "https://youtube.com",
        "tip": "Локти зафиксированы и направлены строго вверх, работает только предплечье."
    },
    "Отжимания на брусьях (акцент на трицепс)": {
        "video": "https://youtube.com",
        "tip": "Держите корпус вертикально, а локти прижимайте ближе к телу."
    },
    "Подтягивания прямым хватом": {
        "video": "https://youtube.com",
        "tip": "Тянитесь грудью к перекладине, сводя лопатки в нижней и верхней точках."
    }
}

def render_card(bg1, bg2, icon, title, sub=""):
    st.markdown(f"""
    <div class="visual-card" style="background: linear-gradient(135deg, {bg1} 0%, {bg2} 100%);">
        <div class="vc-icon">{icon}</div>
        <div class="vc-title">{title}</div>
        <div class="vc-sub">{sub}</div>
    </div>
    """, unsafe_allow_html=True)

for k, v in {"gender": "Мужской", "goal": "mass", "fmt": "fullbody", "location": "Тренажерный зал"}.items():
    if k not in st.session_state:
        st.session_state[k] = v

def pick_exercises(loc, eq_list, muscle, count):
    if loc == "Тренажерный зал":
        pool = EXERCISES_DB["gym"].get(muscle, [])
    else:
        # Приоритет отдаётся выбранному инвентарю (гантели, турник, брусья, резинки)
        gear_eq = [eq for eq in eq_list if eq != "bodyweight"]
        gear_pool = [
            ex for eq in gear_eq
            for ex in EXERCISES_DB["home"].get(eq, {}).get(muscle, [])
        ]
        # Упражнения со своим весом добавляются в конец списка, если инвентаря не хватило
        bw_pool = EXERCISES_DB["home"].get("bodyweight", {}).get(muscle, []) if "bodyweight" in eq_list else []
        pool = list(dict.fromkeys(gear_pool + bw_pool))

    if not pool:
        pool = EXERCISES_DB["home"].get("bodyweight", {}).get(muscle, [])

    unique_pool = list(dict.fromkeys(pool))
    if not unique_pool:
        return ["Упражнение не найдено в базе"]
    return [unique_pool[i % len(unique_pool)] for i in range(count)]

with st.sidebar:
    render_card("#0f172a", "#1e3a8a", "⚡", "SPLITWEAVER", "Гид и конструктор")
    st.markdown("### 🧭 Навигатор по странице")
    st.markdown("""
    <a class="nav-link" href="#nuances">📌 Главные нюансы тренировок</a>
    <a class="nav-link" href="#muscles-intro">🧬 Особенности групп мышц</a>
    <div style="padding-left: 0.8rem;">
        <a class="nav-link" href="#m-chest">🫁 Грудные мышцы</a>
        <a class="nav-link" href="#m-back">🦅 Мышцы спины</a>
        <a class="nav-link" href="#m-legs">🦵 Ноги и ягодицы</a>
        <a class="nav-link" href="#m-shoulders">🛡️ Плечи (Дельты)</a>
        <a class="nav-link" href="#m-arms">💪 Руки (Бицепс / Трицепс)</a>
        <a class="nav-link" href="#m-core">🧱 Пресс и мышцы кора</a>
    </div>
    <a class="nav-link" href="#nutrition">🥗 Основы питания и БЖУ</a>
    <a class="nav-link" style="background: linear-gradient(90deg, #2563eb, #0284c7); color: white; font-weight: 700; margin-top: 0.5rem;" href="#constructor">🚀 Составить свою программу</a>
    <a class="nav-link" href="#resources">📚 Полезные ресурсы</a>
    """, unsafe_allow_html=True)
    st.divider()
    st.info("💡 **Совет:** Меняйте программу каждые 6–8 недель для стабильного прогресса.")

st.markdown("""
<div class="main-banner-img">
    <div class="main-banner-icon">🏋️‍♂️🔥</div>
    <div class="main-banner-label">SPLITWEAVER TRAINING</div>
    <div class="main-banner-sub">Научный подход к построению тела и персональный генератор сплитов</div>
</div>
""", unsafe_allow_html=True)
# --- РАЗДЕЛ 1: ГЛАВНЫЕ НЮАНСЫ ---
st.markdown('<div id="nuances"></div>', unsafe_allow_html=True)
st.header("📌 Главные нюансы эффективных тренировок")
st.write("Прежде чем переходить к выбору упражнений, важно понять фундаментальные законы физиологии. Без них даже самая дорогая программа не даст результата.")

n_col1, n_col2, n_col3 = st.columns(3, gap="medium")
with n_col1:
    with st.container(border=True):
        render_card("#1e3a8a", "#2563eb", "📈", "Прогрессия нагрузок", "Главный стимул роста")
        st.write("Мышцы адаптируются к стрессу. Чтобы они росли, нужно плавно увеличивать рабочий вес, число повторений или сокращать время отдыха между подходами.")
with n_col2:
    with st.container(border=True):
        render_card("#065f46", "#059669", "🔋", "Суперкомпенсация", "Рост происходит во сне")
        st.write("На тренировке мы лишь запускаем микроповреждения волокон. Реальное восстановление и укрепление происходит в течение 48–72 часов при достаточном сне и белке.")
with n_col3:
    with st.container(border=True):
        render_card("#7c2d12", "#ea580c", "🎯", "Техника важнее веса", "Контроль и амплитуда")
        st.write("Читинг и инерция воруют нагрузку у целевой мышцы и перегружают суставы. Работайте в полную амплитуду с подконтрольной негативной фазой (2–3 секунды опускания).")

st.subheader("📊 Наглядная физиология: как растёт сила и выносливость")
g_col1, g_col2 = st.columns(2, gap="medium")

with g_col1:
    with st.container(border=True):
        st.markdown("**Волна суперкомпенсации после тренировки (%)**")
        supercomp_df = pd.DataFrame({
            "Часы после тренировки": ["0ч (Старт)", "12ч (Утомление)", "24ч (Восстановление)", "48ч (Пик роста)", "72ч (Пик силы)", "96ч (Спад)"],
            "Уровень работоспособности (%)": [100, 75, 92, 112, 115, 102]
        }).set_index("Часы после тренировки")
        st.line_chart(supercomp_df, height=230, color="#2563eb")
        st.caption("Идеальное время для следующей тренировки той же группы мышц — спустя 48–72 часа.")
with g_col2:
    with st.container(border=True):
        st.markdown("**Оптимальный недельный объём (рабочих подходов в неделю)**")
        volume_df = pd.DataFrame({
            "Группа мышц": ["Ноги", "Спина", "Грудь", "Плечи", "Руки", "Пресс"],
            "1. Минимум": [8, 8, 8, 6, 6, 4],
            "2. Оптимум для роста": [16, 16, 14, 14, 12, 10]
        }).set_index("Группа мышц")
        st.bar_chart(volume_df, height=230, stack=False, color=["#38bdf8", "#10b981"])
        st.caption("Крупные мышечные массивы требуют большего объёма работы, чем мелкие.")
st.divider()

# --- РАЗДЕЛ 2: ОСОБЕННОСТИ КАЖДОЙ ГРУППЫ МЫШЦ ---
st.markdown('<div id="muscles-intro"></div>', unsafe_allow_html=True)
st.header("🧬 А теперь об особенностях каждой группы мышц")
st.write("Каждая мышечная группа имеет уникальную анатомию, соотношение быстрых и медленных волокон и оптимальный диапазон повторений.")

muscles_info = [
    {
        "id": "m-chest",
        "title": "🫁 Грудные мышцы (Большая и малая грудные)",
        "bg": ("#7f1d1d", "#dc2626"),
        "subtitle": "Отвечают за жимовые движения и приведение руки к корпусу",
        "fibers": "Преобладают быстрые мышечные волокна (до 60%) — отлично откликаются на силовую работу с весами.",
        "tips": "Верх груди (ключичная часть) часто отстаёт. Начинайте тренировку с жима под углом 30°, а затем переходите к горизонтальным жимам и сведениям.",
        "reps": "6–10 повторений в базе, 12–15 в изоляции | Отдых: 2–3 мин"
    },
    {
        "id": "m-back",
        "title": "🦅 Мышцы спины (Широчайшие, трапеции, разгибатели)",
        "bg": ("#1e3a8a", "#0284c7"),
        "subtitle": "Формируют V-образный силуэт, ширину и толщину корпуса",
        "fibers": "Смешанный тип волокон (50/50) — требует сочетания тяжёлых тяг и многоповторной работы.",
        "tips": "Делите движения на вертикальные тяги (подтягивания, тяга верхнего блока — дают ширину) и горизонтальные тяги (тяга в наклоне, тяга к поясу — дают толщину). Тяните локтями, а не бицепсом.",
        "reps": "8–12 повторений | Отдых: 90–120 сек"
    },
    {
        "id": "m-legs",
        "title": "🦵 Ноги и ягодицы (Квадрицепс, бицепс бедра, ягодичные)",
        "bg": ("#064e3b", "#059669"),
        "subtitle": "Самый крупный мышечный массив тела — фундамент гормонального отклика",
        "fibers": "Квадрицепс и ягодицы любят тяжелую базу, а задняя поверхность бедра — взрывную и растягивающую нагрузку.",
        "tips": "Обязательно включайте как коленно-доминантные движения (приседания, выпады), так и тазово-доминантные (румынская тяга, ягодичный мост).",
        "reps": "8–12 повторений (икры 15–20) | Отдых: 2–3 мин"
    },
    {
        "id": "m-shoulders",
        "title": "🛡️ Плечи (Передний, средний и задний пучки дельт)",
        "bg": ("#4c1d95", "#7c3aed"),
        "subtitle": "Визуально расширяют верх тела и создают спортивные пропорции",
        "fibers": "Высокая доля выносливых волокон — лучше реагируют на умеренные веса и жжение.",
        "tips": "Передняя дельта активно работает в жимах на грудь, поэтому делайте главный упор на средний пучок (махи в стороны) и задний пучок (обратные разведения).",
        "reps": "12–18 повторений | Отдых: 60–90 сек"
    },
    {
        "id": "m-arms",
        "title": "💪 Руки (Бицепс, трицепс и предплечья)",
        "bg": ("#7c2d12", "#d97706"),
        "subtitle": "Трицепс занимает около 60% объёма плеча, бицепс — 40%",
        "fibers": "Быстро восстанавливаются, но легко перегружаются при избытке изолирующих упражнений.",
        "tips": "Фиксируйте локти в одном положении. Для трицепса обязательно используйте упражнения с подъёмом рук над головой (французский жим) для растяжения длинной головки.",
        "reps": "10–15 повторений | Отдых: 60–75 сек"
    },
    {
        "id": "m-core",
        "title": "🧱 Пресс и мышцы кора (Прямая, косые и поперечная мышцы)",
        "bg": ("#1e293b", "#475569"),
        "subtitle": "Стабилизируют позвоночник во всех базовых упражнениях",
        "fibers": "Преимущественно медленные тонические волокна — созданы для длительного удержания напряжения.",
        "tips": "Тренируйте пресс как обычную мышцу с отягощением (скручивания на блоке, подъёмы ног в висе), а рельеф проявится при снижении процента подкожного жира.",
        "reps": "15–20 повторений или статика 45–60 сек | Отдых: 45 сек"
    }
]

def render_muscle_visual(bg1, bg2, icon, focus_area, key_lifts):
    st.markdown(f"""
    <div style="
        height: 270px; border-radius: 14px;
        background: linear-gradient(145deg, {bg1}22 0%, {bg2}44 100%);
        border: 1px solid {bg2}66;
        display: flex; flex-direction: column; align-items: center; justify-content: center;
        padding: 1.5rem; text-align: center;
    ">
        <div style="font-size: 4rem; margin-bottom: 0.6rem;">{icon}</div>
        <div style="font-weight: 700; font-size: 1.05rem; letter-spacing: 0.5px; margin-bottom: 0.4rem;">
            ФОКУС: {focus_area.upper()}
        </div>
        <div style="font-size: 0.88rem; opacity: 0.85; line-height: 1.4;">
            <b>База:</b> {key_lifts}
        </div>
    </div>
    """, unsafe_allow_html=True)

visual_meta = {
    "m-chest": ("🫁", "Верхний и средний пучки", "Жим лёжа, жим под углом, брусья"),
    "m-back": ("🦅", "Широчайшие и трапеции", "Подтягивания, тяга в наклоне, тяга блока"),
    "m-legs": ("🦵", "Квадрицепс, бицепс бедра, ягодицы", "Приседания, румынская тяга, выпады"),
    "m-shoulders": ("🛡️", "Средняя и задняя дельты", "Армейский жим, махи в стороны, тяга к лицу"),
    "m-arms": ("💪", "Длинная головка трицепса и бицепс", "Французский жим, подъём штанги, молотки"),
    "m-core": ("🧱", "Прямая и поперечная мышцы", "Подъём ног в висе, планка, скручивания")
}

for m in muscles_info:
    st.markdown(f'<div id="{m["id"]}"></div>', unsafe_allow_html=True)
    with st.container(border=True):
        c_text, c_img = st.columns([1.4, 1], gap="medium")
        with c_text:
            st.markdown(f"""
            <div class="muscle-banner" style="background: linear-gradient(135deg, {m['bg'][0]} 0%, {m['bg'][1]} 100%);">
                <h3>{m['title']}</h3>
                <p>{m['subtitle']}</p>
            </div>
            """, unsafe_allow_html=True)
            st.markdown(f"**🧬 Тип волокон:** {m['fibers']}")
            st.markdown(f"**💡 Главный нюанс:** {m['tips']}")
            st.info(f"**⏱ Оптимальный режим:** {m['reps']}")
        with c_img:
            v_icon, v_focus, v_lifts = visual_meta[m["id"]]
            render_muscle_visual(m["bg"][0], m["bg"][1], v_icon, v_focus, v_lifts)
# --- РАЗДЕЛ 3: ОСНОВЫ ПРАВИЛЬНОГО ПИТАНИЯ ---
st.divider()
st.markdown('<div id="nutrition"></div>', unsafe_allow_html=True)
st.header("🥗 Питание — 70% успеха в построении тела")
st.write("Тренировки лишь задают стимул, но строительный материал и энергию организм берёт из еды. Без контроля калорийности и белка прогресс быстро остановится.")

nut_col1, nut_col2, nut_col3 = st.columns(3, gap="medium")
with nut_col1:
    with st.container(border=True):
        render_card("#065f46", "#10b981", "⚖️", "Энергетический баланс", "Главная формула веса")
        st.write("**Для набора массы** нужен профицит +10–15% от нормы калорий. **Для похудения** — умеренный дефицит −15–20% без жёстких голодовок.")
with nut_col2:
    with st.container(border=True):
        render_card("#1e3a8a", "#3b82f6", "🥩", "Приоритет белка", "1.6 – 2.2 г на кг веса")
        st.write("Белок защищает мышцы от разрушения и даёт долгое чувство сытости. Включайте источник белка (мясо, рыба, яйца, творог, бобовые) в каждый приём пищи.")
with nut_col3:
    with st.container(border=True):
        render_card("#92400e", "#f59e0b", "🍽️", "Правило тарелки", "Простой контроль без весов")
        st.write("Делите тарелку так: **1/2** — овощи и зелень (клетчатка), **1/4** — нежирный белок, **1/4** — сложные углеводы (крупы, макароны из твёрдых сортов, картофель).")

with st.container(border=True):
    cc_text, cc_btn = st.columns([2.2, 1], vertical_alignment="center", gap="medium")
    with cc_text:
        st.markdown("### 🧮 Хочешь рассчитать точную норму калорий, БЖУ и составить рацион?")
        st.write(
            "Подробно ознакомиться с расчётом суточной калорийности, балансом нутриентов и подобрать продукты под свою цель можно в нашем отдельном сервисе **CalorieCraft**."
        )
    with cc_btn:
        st.link_button(
            "🥗 Подробнее ознакомиться здесь (CalorieCraft) ↗",
            "https://caloriecraft.streamlit.app",
            type="primary",
            use_container_width=True
        )

# --- РАЗДЕЛ 4: КОНСТРУКТОР ПРОГРАММЫ ---
st.divider()
st.markdown('<div id="constructor"></div>', unsafe_allow_html=True)
st.markdown("""
<div class="hero-box">
    <h1>🚀 Конструктор персональной программы SplitWeaver</h1>
    <p>Теория изучена — пора переходить к практике. Укажи свои параметры, выбери цель и доступный инвентарь, чтобы получить готовый план.</p>
</div>
""", unsafe_allow_html=True)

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
    if fmt_code == "fullbody":
        days_opts = [2, 3, 4]
    elif fmt_code == "upperlower":
        days_opts = [3, 4, 5]
    else:
        days_opts = [4, 5, 6]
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
                st.markdown(
                    f'<div class="ex-card">'
                    f'<div class="ex-title">{i}. {name}</div>'
                    f'<div class="ex-meta">📊 <b>Объём:</b> {s} &nbsp;&nbsp;|&nbsp;&nbsp; ⏱ <b>Отдых:</b> {r}</div>'
                    f'</div>',
                    unsafe_allow_html=True
                )

                media = EXERCISE_MEDIA.get(name, {})
                with st.expander(f"🎬 Техника выполнения: {name}"):
                    if "tip" in media:
                        st.write(f"**Ключевой акцент:** {media['tip']}")
                    if "video" in media:
                        st.video(media["video"])
                    elif "image" in media:
                        st.image(media["image"], use_container_width=True)
                    else:
                        q = quote_plus(f"{name} техника выполнения")
                        ya_url = f"https://ya.ru{q}"
                        vk_url = f"https://vkvideo.ru{q}"
                        yt_url = f"https://youtube.com{q}"
                        st.markdown(
                            f"🔎 **Посмотреть видеоразбор техники:**  \n"
                            f"• [Смотреть в Яндекс Видео]({ya_url})  \n"
                            f"• [Смотреть в VK Видео]({vk_url})  \n"
                            f"• [Смотреть на YouTube]({yt_url})"
                        )

                raw_lines.append(f"  {i}. {name} — {s} (Отдых: {r})")
            raw_lines.append("")

    st.download_button("⬇ Скачать готовую программу (.txt)", data="\n".join(raw_lines), file_name="SplitWeaver_Program.txt", mime="text/plain", key="btn_download_txt", type="primary", use_container_width=True)

# --- ПОДВАЛ: ПОЛЕЗНЫЕ РЕСУРСЫ И ДИСКЛЕЙМЕР ---
st.divider()
st.markdown('<div id="resources"></div>', unsafe_allow_html=True)
st.subheader("📚 Полезные сайты и инструменты для тренировок")

res_col1, res_col2, res_col3 = st.columns(3, gap="medium")

with res_col1:
    with st.container(border=True):
        st.markdown("#### 🥗 Питание и подсчёт")
        st.markdown(
            "• [**CalorieCraft**](https://caloriecraft.streamlit.app) — расчёт калорий, БЖУ и конструктор рациона  \n"
            "• [**FatSecret**](https://fatsecret.ru) — крупная база калорийности продуктов и дневник питания  \n"
            "• [**Мой Здоровый Рацион**](https://health-diet.ru) — подробный справочник нутриентов и витаминов"
        )

with res_col2:
    with st.container(border=True):
        st.markdown("#### 🧬 Анатомия и техника")
        st.markdown(
            "• [**MuscleWiki**](https://musclewiki.com) — интерактивная карта мышц с гифками упражнений под любой инвентарь  \n"
            "• [**ExRx.net**](https://exrx.net) — фундаментальная энциклопедия биомеханики и кинезиологии  \n"
            "• [**Strength Level**](https://strengthlevel.com) — таблица силовых нормативов по весу и возрасту"
        )

with res_col3:
    with st.container(border=True):
        st.markdown("#### ✅ Мини-чек-лист прогресса")
        st.markdown(
            "• 💧 **Вода:** 30–35 мл на 1 кг веса тела в день  \n"
            "• 😴 **Сон:** 7–9 часов для полноценного выброса гормона роста  \n"
            "• 📓 **Дневник:** записывайте рабочие веса, чтобы видеть прогрессию"
        )

st.write("")
st.caption(
    "⚠️ **Важное примечание:** Все материалы, расчёты и тренировочные программы в приложении **SplitWeaver** носят исключительно ознакомительный и рекомендательный характер. "
    "Они не заменяют консультацию врача, спортивного медика или сертифицированного тренера. Перед началом интенсивных физических нагрузок или изменением рациона убедитесь в отсутствии медицинских противопоказаний."
)
