import streamlit as st
import numpy as np
import pandas as pd
import plotly.graph_objects as go

# =====================================================
# VINCA REACTOR LAB 3.0
# Образовни приказ и симулација нуклеарних реактора
# =====================================================

st.set_page_config(
    page_title="ВИНЧА – ЛАБОРАТОРИЈА НУКЛЕАРНИХ РЕАКТОРА",
    page_icon="⚛️",
    layout="wide"
)

# =====================================================
# DESIGN
# =====================================================

st.markdown("""
<style>
.stApp {
    background-color: #101923;
    color: #E7EDF3;
}
[data-testid="stSidebar"] {
    background-color: #192735;
}
h1, h2, h3 {
    color: #E7EDF3 !important;
}
.info-card {
    background: #1D3041;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #30495E;
    margin-bottom: 10px;
}
.small-text {
    color: #A9BAC9;
    font-size: 13px;
}
</style>
""", unsafe_allow_html=True)

# =====================================================
# SESSION STATE
# =====================================================

if "simulator_open" not in st.session_state:
    st.session_state.simulator_open = False


def close_simulator():
    st.session_state.simulator_open = False


# =====================================================
# HEADER
# =====================================================

st.title("⚛️ ВИНЧА – ЛАБОРАТОРИЈА НУКЛЕАРНИХ РЕАКТОРА")
st.caption(
    "НУКЛЕАРНА ИСТРАЖИВАЧКА ЛАБОРАТОРИЈА | RA / RB "
    "| Образовна платформа за симулацију"
)

st.divider()

# =====================================================
# REACTOR SELECTION
# =====================================================

st.header("01 | ИЗБОР РЕАКТОРА")

st.write(
    "Изабери истраживачки нуклеарни реактор "
    "да би се приказале његове основне карактеристике "
    "и специфичности пре почетка симулације."
)

reactor = st.selectbox(
    "ИЗАБЕРИ РЕАКТОР",
    [
        "RA – Истраживачки реактор са тешком водом",
        "RB – Истраживачки реактор нулте снаге"
    ],
    key="reactor_choice",
    on_change=close_simulator
)

is_ra = reactor.startswith("RA")

# =====================================================
# RA INFORMATION PAGE
# =====================================================

if is_ra:

    st.divider()

    st.header("RA | ИСТРАЖИВАЧКИ РЕАКТОР СА ТЕШКОМ ВОДОМ")

    st.markdown(
        "### Истраживачки реактор велике специфичне снаге"
    )

    st.write(
        "Реактор RA представља термални, хетерогени, "
        "вишенаменски истраживачки реактор танк-типа. "
        "Намењен је истраживањима из области нуклеарне "
        "физике и другим научним областима у којима "
        "се користе неутронско и гама зрачење."
    )

    st.write(
        "Пуштен је у рад децембра 1959. године. "
        "Његова конструкција подразумева више међусобно "
        "повезаних система, међу којима посебно место "
        "заузимају системи за хлађење, регулацију снаге "
        "и безбедност реактора."
    )

    st.image(
        "https://upload.wikimedia.org/wikipedia/commons/thumb/"
        "0/0b/Nuclear_reactor_pool.jpg/"
        "640px-Nuclear_reactor_pool.jpg",
        caption="Илустративни приказ истраживачког реактора",
        use_container_width=True
    )

    st.subheader("Основне техничке карактеристике")

    ra_data = {
        "Карактеристика": [
            "Тип реактора",
            "Модератор",
            "Расхладно средство",
            "Номинална снага",
            "Максимална снага",
            "Гориво",
            "Проток воде",
            "Почетак рада"
        ],
        "Вредност": [
            "Термални, хетерогени, танк-типа",
            "Тешка вода (D₂O)",
            "Тешка и обична вода (D₂O/H₂O)",
            "6,5 MW",
            "10 MW",
            "Дисперзионо оксидно уранско гориво, 80,1% U-235",
            "До 520 m³/h",
            "Децембар 1959."
        ]
    }

    st.dataframe(
        pd.DataFrame(ra_data),
        use_container_width=True,
        hide_index=True
    )

    st.subheader("Главни системи реактора")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div class="info-card">
        <h4>01 | Систем хлађења</h4>
        Хлађење тешком и техничком водом.
        </div>
        <div class="info-card">
        <h4>02 | Систем регулације</h4>
        Регулација снаге и управљање радом реактора.
        </div>
        <div class="info-card">
        <h4>03 | Систем хелијума</h4>
        Посебан технолошки систем постројења.
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="info-card">
        <h4>04 | Дозиметријски систем</h4>
        Праћење радијационих параметара.
        </div>
        <div class="info-card">
        <h4>05 | Електрично напајање</h4>
        Систем за снабдевање електричном енергијом.
        </div>
        <div class="info-card">
        <h4>06 | Транспорт горива</h4>
        Систем намењен транспорту горивних елемената.
        </div>
        """, unsafe_allow_html=True)

    st.subheader("На шта треба обратити пажњу?")

    st.warning("""
    RA је реактор снаге, па су за анализу његовог рада
    посебно значајни:

    - Одвођење топлоте из језгра.
    - Проток расхладног средства.
    - Пренос топлоте.
    - Регулација снаге.
    - Поузданост система за хлађење.
    - Праћење температурних промена.
    """)

    st.info(
        "У симулатору ће се зато за RA посебно пратити "
        "релативни индекс снаге, температурни индекси "
        "и индекс протока расхладног средства."
    )

# =====================================================
# RB INFORMATION PAGE
# =====================================================

else:

    st.divider()

    st.header("RB | ИСТРАЖИВАЧКИ РЕАКТОР НУЛТЕ СНАГЕ")

    st.markdown(
        "### Истраживачки реактор мале снаге"
    )

    st.write(
        "Реактор RB представља први реакторски систем "
        "изграђен у Југославији према идејним и "
        "конструктивним решењима стручњака из Института "
        "за нуклеарне науке у Винчи."
    )

    st.write(
        "Постао је критичан крајем априла 1958. године, "
        "а званично је пуштен у рад 17. маја исте године. "
        "Основна намена била су прецизна мерења и "
        "истраживања критичних услова реакторских решетки."
    )

    st.image(
        "https://upload.wikimedia.org/wikipedia/commons/thumb/"
        "0/0b/Nuclear_reactor_pool.jpg/"
        "640px-Nuclear_reactor_pool.jpg",
        caption="Илустративни приказ истраживачког реактора",
        use_container_width=True
    )

    st.subheader("Основне техничке карактеристике")

    rb_data = {
        "Карактеристика": [
            "Тип реактора",
            "Модератор",
            "Гориво",
            "Номинална снага",
            "Хлађење",
            "Биолошка заштита",
            "Маса тешке воде",
            "Контрола реактивности",
            "Почетак рада"
        ],
        "Вредност": [
            "Термални истраживачки реактор",
            "Тешка вода (D₂O)",
            "Природни уран и уран обогаћен до 2% и 80%",
            "Променљива, до 10 kW термалне снаге",
            "Нема посебан систем за одвођење топлоте",
            "Без биолошке заштите",
            "6380 kg",
            "Промена нивоа тешке воде и померање контролне шипке",
            "17. мај 1958."
        ]
    }

    st.dataframe(
        pd.DataFrame(rb_data),
        use_container_width=True,
        hide_index=True
    )

    st.subheader("Посебности конструкције")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div class="info-card">
        <h4>01 | Мала снага</h4>
        Реактор ради на малим снагама, до 10 kW
        термалне снаге.
        </div>
        <div class="info-card">
        <h4>02 | Језгро</h4>
        Променљив облик и распоред горивних елемената.
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="info-card">
        <h4>03 | Модератор</h4>
        Тешка вода има улогу успоравања неутрона.
        </div>
        <div class="info-card">
        <h4>04 | Контрола</h4>
        Реактивност се регулише нивоом тешке воде
        и контролном шипком.
        </div>
        """, unsafe_allow_html=True)

    st.subheader("На шта треба обратити пажњу?")

    st.warning("""
    RB се битно разликује од реактора RA.

    - Нема посебан систем за одвођење топлоте.
    - Ради на знатно мањој снази.
    - Нема биолошку заштиту у описаној конфигурацији.
    - Његова основна намена је истраживање неутронских
      и критичних услова.
    - Контрола реактивности остварује се променом
      нивоа тешке воде и контролним шипкама.
    """)

    st.info(
        "У симулатору ће се зато за RB пратити "
        "релативни неутронски одзив и промене реактивности. "
        "Неће се приказивати температуре као код реактора RA."
    )

# =====================================================
# SOURCE AND SIMULATOR ENTRY
# =====================================================

st.divider()

st.caption(
    "Техничке карактеристике: подаци из научноистраживачког "
    "рада о реакторима RA и RB у Винчи."
)

st.markdown("### СПРЕМАН/НА ЗА ПОЧЕТАК?")

st.write(
    "Након упознавања са конструкцијом и карактеристикама "
    "изабраног реактора, можеш прећи на интерактивну "
    "симулацију његовог поједностављеног математичког модела."
)

if not st.session_state.simulator_open:

    if st.button(
        "⚛️ ПОКРЕНИ СИМУЛАТОР РЕАКТОРА",
        use_container_width=True,
        type="primary"
    ):
        st.session_state.simulator_open = True
        st.rerun()

# =====================================================
# SIMULATOR
# =====================================================

if st.session_state.simulator_open:

    st.divider()

    st.header("02 | СИМУЛАТОР РЕАКТОРА")

    st.success(f"Изабрани реактор: {reactor}")

    if st.button("← НАЗАД НА ИНФОРМАЦИЈЕ О РЕАКТОРУ"):
        st.session_state.simulator_open = False
        st.rerun()

    st.markdown("### ПОЧЕТНИ УСЛОВИ")

    st.sidebar.divider()
    st.sidebar.header("УПРАВЉАЊЕ СИМУЛАЦИЈОМ")

    moderator = st.sidebar.slider(
        "Индекс модератора (%)",
        50, 150, 100
    )

    rods = st.sidebar.slider(
        "Уметнутост контролних шипки (%)",
        0, 100, 50
    )

    if is_ra:
        coolant = st.sidebar.slider(
            "Индекс протока расхладног средства (%)",
            0, 150, 100
        )
    else:
        coolant = 100

    st.sidebar.divider()
    st.sidebar.subheader("ПОРЕМЕЋАЈ")

    if is_ra:
        scenarios = [
            "Без поремећаја",
            "Смањење протока расхладног средства",
            "Промена параметара модератора",
            "Промена положаја контролних шипки",
            "Губитак спољашњег напајања електричном енергијом",
            "Комбиновани поремећај"
        ]
    else:
        scenarios = [
            "Без поремећаја",
            "Промена параметара модератора",
            "Промена положаја контролних шипки",
            "Комбиновани поремећај"
        ]

    scenario = st.sidebar.selectbox(
        "Изабери сценарио",
        scenarios
    )

    severity = st.sidebar.slider(
        "Интензитет поремећаја (%)",
        0, 100, 50
    )

    start_time = st.sidebar.slider(
        "Почетак поремећаја",
        1, 50, 10
    )

    duration = st.sidebar.slider(
        "Трајање симулације",
        20, 120, 60
    )

    # =================================================
    # MATHEMATICAL MODEL
    # =================================================

    dt = 0.1
    time = np.arange(0, duration + dt, dt)

    response = 100.0
    fuel_temp = 100.0
    coolant_temp = 100.0
    protection = 0.0

    protection_triggered = False
    trip_time = None

    results = []
    events = []

    for t in time:

        active = t >= start_time
        intensity = severity / 100 if active else 0.0

        moderator_effect = (
            0.08 * (moderator - 100) / 50
        )

        rod_effect = (
            -0.12 * (rods - 50) / 50
        )

        disturbance = 0.0
        flow = coolant / 100

        if scenario == "Смањење протока расхладног средства" and is_ra:
            flow *= (1 - 0.85 * intensity)

        elif scenario == "Промена параметара модератора":
            disturbance = 0.12 * intensity

        elif scenario == "Промена положаја контролних шипки":
            disturbance = 0.16 * intensity

        elif scenario == "Губитак спољашњег напајања електричном енергијом" and is_ra:
            flow *= (1 - 0.85 * intensity)

        elif scenario == "Комбиновани поремећај":
            disturbance = 0.12 * intensity

            if is_ra:
                flow *= (1 - 0.55 * intensity)

        flow = max(0.05, flow)

        feedback = (
            -0.0008 * (fuel_temp - 100)
            if is_ra else 0.0
        )

        reactivity = (
            moderator_effect
            + rod_effect
            + disturbance
            + feedback
            - 0.18 * protection
        )

        d_response = (
            response * reactivity * 0.6
            - 0.04 * (response - 100)
            - 0.9 * protection * response
        )

        response = max(
            0,
            response + d_response * dt
        )

        # RA thermal response
        if is_ra:

            if protection_triggered:
                heat_load = (
                    0.07 * np.exp(
                        -(t - trip_time) / 20
                    )
                )
            else:
                heat_load = response / 100

            d_fuel = (
                0.16 * (heat_load - flow)
                - 0.08 * (fuel_temp - coolant_temp) / 100
            ) * 100

            d_coolant = (
                0.08 * (fuel_temp - coolant_temp)
                + 0.04 * (heat_load - flow) * 100
                - 0.025 * (coolant_temp - 100)
            )

            fuel_temp = max(
                0, fuel_temp + d_fuel * dt
            )

            coolant_temp = max(
                0, coolant_temp + d_coolant * dt
            )

        # Illustrative protection threshold
        if is_ra:
            danger = (
                response >= 150
                or fuel_temp >= 130
                or coolant_temp >= 125
            )
        else:
            danger = response >= 150

        if danger and not protection_triggered:

            protection_triggered = True
            trip_time = t

            events.append({
                "Време": round(t, 2),
                "Догађај": "Илустративно активирање заштитног система"
            })

        if protection_triggered:
            protection = min(
                1.0,
                protection + 0.5 * dt
            )

        if is_ra:

            results.append({
                "Време": t,
                "Индекс релативне снаге": response,
                "Индекс температуре горива": fuel_temp,
                "Индекс температуре расхладног средства": coolant_temp,
                "Индекс протока расхладног средства": flow * 100,
                "Индекс реактивности": reactivity,
                "Активираност заштитног система (%)": protection * 100,
                "Индекс заостале топлоте": heat_load * 100
            })

        else:

            results.append({
                "Време": t,
                "Индекс неутронског одзива": response,
                "Индекс реактивности": reactivity,
                "Активираност заштитног система (%)": protection * 100
            })

    df = pd.DataFrame(results)

    events.insert(0, {
        "Време": start_time,
        "Догађај": f"Почетак поремећаја: {scenario}"
    })

    if not protection_triggered:
        events.append({
            "Време": duration,
            "Догађај": "Праг за активирање заштитног система није достигнут"
        })

    # =================================================
    # RESULTS
    # =================================================

    st.divider()
    st.header("03 | РЕЗУЛТАТИ СИМУЛАЦИЈЕ")

    final_response = df.iloc[-1, 1]
    max_response = df.iloc[:, 1].max()

    if protection_triggered:
        status = "ЗАШТИТНИ СИСТЕМ ЈЕ АКТИВИРАН"
        st.error(status)

    elif max_response > 130:
        status = "ОДСТУПАЊЕ ОД РЕФЕРЕНТНЕ ВРЕДНОСТИ"
        st.warning(status)

    else:
        status = "РЕЛАТИВНО СТАБИЛНО"
        st.success(status)

    c1, c2, c3 = st.columns(3)

    if is_ra:
        c1.metric(
            "Коначни индекс релативне снаге",
            f"{final_response:.2f}"
        )

        c2.metric(
            "Максимални индекс релативне снаге",
            f"{max_response:.2f}"
        )

    else:
        c1.metric(
            "Коначни неутронски одзив",
            f"{final_response:.2f}"
        )

        c2.metric(
            "Максимални неутронски одзив",
            f"{max_response:.2f}"
        )

    c3.metric(
        "Заштитни систем",
        "АКТИВАН" if protection_triggered else "НЕАКТИВАН"
    )

    if is_ra:

        c4, c5, c6 = st.columns(3)

        c4.metric(
            "Коначни индекс температуре горива",
            f"{fuel_temp:.2f}"
        )

        c5.metric(
            "Максимални индекс температуре горива",
            f"{df['Индекс температуре горива'].max():.2f}"
        )

        c6.metric(
            "Индекс протока расхладног средства",
            f"{df['Индекс протока расхладног средства'].iloc[-1]:.2f}%"
        )

    # =================================================
    # RESPONSE GRAPH
    # =================================================

    st.divider()
    st.header("04 | ОДЗИВ РЕАКТОРА")

    fig1 = go.Figure()

    fig1.add_trace(go.Scatter(
        x=df["Време"],
        y=df.iloc[:, 1],
        mode="lines",
        name="Одзив реактора",
        line=dict(color="#42B4E8", width=3)
    ))

    fig1.add_hline(
        y=100,
        line_dash="dash",
        annotation_text="Референтни ниво"
    )

    fig1.add_vline(
        x=start_time,
        line_dash="dash",
        line_color="orange",
        annotation_text="Поремећај"
    )

    if protection_triggered:
        fig1.add_vline(
            x=trip_time,
            line_dash="dot",
            line_color="red",
            annotation_text="Заштитни систем"
        )

    fig1.update_layout(
        template="plotly_dark",
        paper_bgcolor="#101923",
        plot_bgcolor="#172533",
        xaxis_title="Време модела",
        yaxis_title="Релативни индекс",
        height=430
    )

    st.plotly_chart(
        fig1,
        use_container_width=True
    )

    # =================================================
    # RA THERMAL GRAPHS
    # =================================================

    if is_ra:

        st.header("05 | ТОПЛОТНИ ОДЗИВ")

        fig2 = go.Figure()

        fig2.add_trace(go.Scatter(
            x=df["Време"],
            y=df["Индекс температуре горива"],
            name="Температура горива",
            line=dict(color="#E7A64B", width=3)
        ))

        fig2.add_trace(go.Scatter(
            x=df["Време"],
            y=df["Индекс температуре расхладног средства"],
            name="Температура расхладног средства",
            line=dict(color="#42B4E8", width=3)
        ))

        fig2.add_hline(
            y=100,
            line_dash="dash",
            annotation_text="Референтни ниво"
        )

        fig2.update_layout(
            template="plotly_dark",
            paper_bgcolor="#101923",
            plot_bgcolor="#172533",
            xaxis_title="Време модела",
            yaxis_title="Релативни индекс температуре",
            height=400
        )

        st.plotly_chart(
            fig2,
            use_container_width=True
        )

        st.header("06 | СИСТЕМ ХЛАЂЕЊА")

        fig3 = go.Figure()

        fig3.add_trace(go.Scatter(
            x=df["Време"],
            y=df["Индекс протока расхладног средства"],
            name="Проток расхладног средства",
            fill="tozeroy",
            line=dict(color="#42B4E8", width=3)
        ))

        fig3.update_layout(
            template="plotly_dark",
            paper_bgcolor="#101923",
            plot_bgcolor="#172533",
            xaxis_title="Време модела",
            yaxis_title="Релативни проток (%)",
            height=350
        )

        st.plotly_chart(
            fig3,
            use_container_width=True
        )

    # =================================================
    # PROTECTION GRAPH
    # =================================================

    st.header("07 | ОДЗИВ ЗАШТИТНОГ СИСТЕМА")

    fig4 = go.Figure()

    fig4.add_trace(go.Scatter(
        x=df["Време"],
        y=df["Активираност заштитног система (%)"],
        name="Заштитни систем",
        fill="tozeroy",
        line=dict(color="#E7A64B", width=3)
    ))

    fig4.update_layout(
        template="plotly_dark",
        paper_bgcolor="#101923",
        plot_bgcolor="#172533",
        xaxis_title="Време модела",
        yaxis_title="Активираност заштитног система (%)",
        height=350
    )

    st.plotly_chart(
        fig4,
        use_container_width=True
    )

    # =================================================
    # EVENT TIMELINE
    # =================================================

    st.divider()
    st.header("08 | ХРОНОЛОГИЈА ДОГАЂАЈА")

    st.dataframe(
        pd.DataFrame(events),
        use_container_width=True,
        hide_index=True
    )

    # =================================================
    # DATA EXPORT
    # =================================================

    st.header("09 | ПОДАЦИ СИМУЛАЦИЈЕ")

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )

    st.download_button(
        "ПРЕУЗМИ РЕЗУЛТАТЕ СИМУЛАЦИЈЕ (CSV)",
        data=df.to_csv(index=False).encode("utf-8"),
        file_name="vinca_reactor_results.csv",
        mime="text/csv"
    )

    # =================================================
    # SCIENTIFIC LIMITATIONS
    # =================================================

    st.divider()
    st.header("НАУЧНА ОГРАНИЧЕЊА")

    st.warning("""
    Ово је образовни нормализовани математички модел.

    Технички подаци о реакторима RA и RB преузети су из
    истраживачког рада, док су коефицијенти симулације
    и прагови за активирање заштитног система хипотетички.

    Модел не израчунава стварну кинетику реактора,
    транспорт неутрона, детаљну термохидраулику,
    оштећење горива нити ослобађање радиоактивних материја.

    Реактор RB се посматра као истраживачки реактор нулте снаге,
    па се на њега не примењује топлотни модел реактора RA.

    Резултати представљају илустративне индексе, а не стварна
    мерења реактора, безбедносне границе или предвиђања акцидената.
    """)

    st.caption(
        "ВИНЧА – ЛАБОРАТОРИЈА НУКЛЕАРНИХ РЕАКТОРА 3.0 | Образовни истраживачки пројекат"
    )