import streamlit as st
import pandas as pd
import altair as alt

st.title("Forecasting-Tool Showcase")

uploaded_er = st.file_uploader(
    "Datei mit der Erfolgsrechnung", accept_multiple_files=False, type="csv"
)
if uploaded_er is not None:
    df_er = pd.read_csv(uploaded_er)


uploaded_bilanz = st.file_uploader(
    "Datei mit der Bilanz", accept_multiple_files=False, type="csv"
)
if uploaded_bilanz is not None:
    df_bilanz = pd.read_csv(uploaded_bilanz)
    
    
    st.session_state["Bilanz"]=df_bilanz

uploaded_ir = st.file_uploader(
    "Datei mit der Investitionsplanung", accept_multiple_files=False, type="csv"
)
if uploaded_ir is not None:
    df_ir = pd.read_csv(uploaded_ir)
    st.session_state["IR"]=df_ir

    df_ir_edited = st.data_editor(st.session_state["IR"], key="ir_key", hide_index=True, num_rows="dynamic")
    #st.bar_chart(df_ir_edited,x="Vorhaben",horizontal=True)
    
    # --- Änderungen erkennen und kumulativ in Bilanz übertragen ---
    if not df_ir_edited.equals(st.session_state["IR"]):

        #bilanz = st.session_state["Bilanz"].copy()
        bilanz = df_bilanz.copy()
        
        # Jahres-Spalten aus IR ermitteln (alles, was kein "Vorhaben" ist)
        ir_year_cols = [c for c in df_ir_edited.columns if c != "Vorhaben"]

        # Investitionssumme pro Jahr aus IR berechnen, Keys als int normalisieren
        invest_pro_jahr_raw = df_ir_edited[ir_year_cols].sum().to_dict()
        invest_pro_jahr = {int(jahr): wert for jahr, wert in invest_pro_jahr_raw.items()}

        ir_years = sorted(invest_pro_jahr.keys())
                
        # Nur die Sachanlagen-Zeilen (Aktiva) betrachten
        sachanlagen = bilanz[bilanz["Bilanzart"] == "Sachanlagen"].copy()
        bilanzgruppe = sachanlagen["Bilanzgruppe"].iloc[0]  # z.B. "Aktiva"

        letztes_bekanntes_jahr = sachanlagen["Jahr"].max()
        letzter_wert = sachanlagen.loc[sachanlagen["Jahr"] == letztes_bekanntes_jahr, "Wert"].iloc[0]
          
        # Alle Jahre von (letztes bekanntes Jahr + 1) bis zum letzten IR-Jahr durchgehen
        neue_zeilen = []
        for jahr in range(int(letztes_bekanntes_jahr) + 1, int(max(ir_years)) + 1):
            investition = invest_pro_jahr.get(jahr,0)  # 0, falls Jahr nicht in IR (z.B. Lückenjahr 2026)
            neuer_wert = letzter_wert + investition
            
            if jahr in sachanlagen["Jahr"].values:
                # bestehendes Jahr aktualisieren
                bilanz.loc[
                    (bilanz["Bilanzart"] == "Sachanlagen") & (bilanz["Jahr"] == jahr),
                    "Wert"
                ] = neuer_wert
            else:
                # neues Jahr ergänzen
                neue_zeilen.append({
                    "Bilanzart": "Sachanlagen",
                    "Bilanzgruppe": bilanzgruppe,
                    "Jahr": jahr,
                    "Wert": neuer_wert,
                })

            letzter_wert = neuer_wert  # Basis für nächstes Jahr

        if neue_zeilen:
            bilanz = pd.concat([bilanz, pd.DataFrame(neue_zeilen)], ignore_index=True)
            bilanz = bilanz.sort_values(["Bilanzart", "Jahr"]).reset_index(drop=True)
        
        df_bilanz=bilanz
        
        st.session_state["IR"] = df_ir_edited
            
        #st.rerun()
        
    # Bilanz zeichnen
    chart_bilanz = (
            alt.Chart(df_bilanz,title='Bilanz')
            .mark_bar()
            .encode(column=alt.Column("Jahr"),x=alt.X("Bilanzgruppe",axis=None),y=alt.Y("Wert"),color=alt.Color("Bilanzart"))
            .configure_view(stroke='transparent')
        )
    st.altair_chart(chart_bilanz)
           
    # Erfolgsrechnung zeichnen    
    chart_er = (
            alt.Chart(df_er,title='Erfolgsrechnung')
            .mark_bar()
            .encode(column=alt.Column("Jahr"),x=alt.X("Kostengruppe",axis=None),y=alt.Y("Wert"),color=alt.Color("Kostenart"))
            .configure_view(stroke='transparent')
        )
    st.altair_chart(chart_er)