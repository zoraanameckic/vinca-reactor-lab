import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="ВИНЧА – Графички приказ", page_icon="⚛️", layout="centered")

st.title("⚛️ ВИНЧА – ГРАФИЧКИ ПРИКАЗ")
st.caption("Изабери модел, унеси податке и направи график.")
st.divider()

model = st.selectbox("1. Изабери модел", ["RA", "RB"])

if model == "RA":
    parameter = st.selectbox(
        "2. Изабери параметар",
        ["Релативна снага", "Температура горива",
         "Температура расхладног средства", "Проток расхладног средства"]
    )
else:
    parameter = st.selectbox(
        "2. Изабери параметар",
        ["Неутронски одзив", "Реактивност"]
    )

st.subheader("3. Унеси податке")
st.write("Унеси време и вредност у табелу. Нове редове можеш додати на дну табеле.")

initial_data = pd.DataFrame({
    "Време": [0.0, 1.0, 2.0],
    "Вредност": [None, None, None]
})

edited_data = st.data_editor(
    initial_data,
    num_rows="dynamic",
    use_container_width=True,
    hide_index=True,
    column_config={
        "Време": st.column_config.NumberColumn("Време"),
        "Вредност": st.column_config.NumberColumn(parameter)
    }
)

data = edited_data.copy()
data["Време"] = pd.to_numeric(data["Време"], errors="coerce")
data["Вредност"] = pd.to_numeric(data["Вредност"], errors="coerce")
data = data.dropna(subset=["Време", "Вредност"]).sort_values("Време")

st.divider()
st.subheader("4. Графички приказ")

if not data.empty:
    fig = px.line(data, x="Време", y="Вредност", markers=True,
                  title=f"{model} – {parameter}")
    fig.update_layout(
        xaxis_title="Време",
        yaxis_title=parameter,
        template="plotly_dark",
        height=450
    )
    st.plotly_chart(fig, use_container_width=True)

    st.download_button(
        "Преузми унете податке (CSV)",
        data=data.to_csv(index=False).encode("utf-8-sig"),
        file_name=f"{model.lower()}_podaci.csv",
        mime="text/csv"
    )
else:
    st.info("Унеси бар један ред са временом и вредношћу да би се приказао график.")

st.caption(
    "График приказује податке које ручно унесеш. "
    "Не израчунава стварне параметре реактора."
)
