import streamlit as st
import pandas as pd
import altair as alt

st.title("Forecasting-Tool Showcase")

uploaded_er = st.file_uploader(
    "Datei mit der Erfolgsrechnung", accept_multiple_files=False, type="csv"
)
if uploaded_er is not None:
    df_er = pd.read_csv(uploaded_er)
    #st.write(df_er)
    #st.bar_chart(df_er,x="Jahr",y="Wert",stack=True,color="Kostenart")
    chart_er = (
        alt.Chart(df_er,title='Erfolgsrechnung')
        .mark_bar()
        .encode(column=alt.Column("Jahr"),x=alt.X("Kostengruppe",axis=None),y=alt.Y("Wert"),color=alt.Color("Kostenart"))
        .configure_view(stroke='transparent')
    )
    st.altair_chart(chart_er)

uploaded_bilanz = st.file_uploader(
    "Datei mit der Bilanz", accept_multiple_files=False, type="csv"
)
if uploaded_bilanz is not None:
    df_bilanz = pd.read_csv(uploaded_bilanz)
    #st.write(df_bilanz)
    #st.bar_chart(df_bilanz,x="Jahr",y="Wert",stack=True,color="Bilanzart")
    chart_bilanz = (
        alt.Chart(df_bilanz,title='Bilanz')
        .mark_bar()
        .encode(column=alt.Column("Jahr"),x=alt.X("Bilanzgruppe",axis=None),y=alt.Y("Wert"),color=alt.Color("Bilanzart"))
        .configure_view(stroke='transparent')
    )
    st.altair_chart(chart_bilanz)

uploaded_ir = st.file_uploader(
    "Datei mit der Investitionsplanung", accept_multiple_files=False, type="csv"
)
if uploaded_ir is not None:
    df_ir = pd.read_csv(uploaded_ir)
    #st.write(df_ir)
    df_ir_edited = st.data_editor(df_ir, key="ir_key")
    st.bar_chart(df_ir_edited,x="Vorhaben",horizontal=True)
    st.write("Here's the value in Session State:")
    st.write(st.session_state["ir_key"])