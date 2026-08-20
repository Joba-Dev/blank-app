import streamlit as st
import pandas as pd
import altair as alt

st.title("Forecasting-Tool Showcase")

uploaded_rechnung = st.file_uploader(
    "Rechnung", accept_multiple_files=False, type="csv"
)
if uploaded_rechnung is not None:
    df_rechnung = pd.read_csv(uploaded_rechnung)
    st.write(df_rechnung)
    st.bar_chart(df_rechnung,x="Jahr",y="Wert",stack=True,color="Kostenart")
    chart = (
        alt.Chart(df_rechnung,title='Erfolgsrechnung')
        .mark_bar()
        .encode(column=alt.Column("Jahr"),x=alt.X("Kostengruppe",axis=None),y=alt.Y("Wert"),color=alt.Color("Kostenart"))
        .configure_view(stroke='transparent')
    )
    st.altair_chart(chart)


uploaded_invest = st.file_uploader(
    "Investitionsplanung", accept_multiple_files=False, type="csv"
)
if uploaded_invest is not None:
    df_invest = pd.read_csv(uploaded_invest)
    st.write(df_invest)