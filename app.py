import streamlit as st
import pandas as pd

# Configurazione della pagina Streamlit
st.set_page_config(
    page_title="Osservatore Calcistico - Mondiale 2026",
    page_icon="⚽",
    layout="wide"
)

# --- DATABASE DATI NAZIONALI (Mockup di dati storici e record richiesti) ---
@st.cache_data
def load_teams_data():
    return {
        "Argentina": {
            "avatar_color": "#74ACDF", "text_color": "#ffffff", "bandiera": "🇦🇷",
            "divisa": "Righe verticali Bianco-Celesti",
            "partite": 88, "vittorie": 49,
            "stadi_famosi": ["Estadio Monumental (Buenos Aires)", "La Bombonera"],
            "ranking_nazionale": 1,
            "scontri_diretti": {"Francia": "6V - 3N - 3P", "Brasile": "42V - 26N - 43P", "USA": "4V - 1N - 2P"},
            "record_gol": "Lionel Messi (106 gol)", "record_presenze": "Lionel Messi (180 presenze)",
            "record_assist": "Lionel Messi (56 assist)", "record_titoli": "Lionel Messi (45 titoli)",
            "giovane_esordio": "Diego Maradona (16 anni, 4 mesi)", "anziano_giocato": "Ángel Di María (36 anni)"
        },
        "Brasile": {
            "avatar_color": "#FED100", "text_color": "#009B3A", "bandiera": "🇧🇷",
            "divisa": "Maglia Gialla, pantaloncini Blu",
            "partite": 114, "vittorie": 76,
            "stadi_famosi": ["Maracanã (Rio de Janeiro)", "Morumbi"],
            "ranking_nazionale": 2,
            "scontri_diretti": {"Argentina": "43V - 26N - 42P", "Francia": "7V - 4N - 5P", "USA": "18V - 0N - 1P"},
            "record_gol": "Neymar (79 gol)", "record_presenze": "Cafu (142 presenze)",
            "record_assist": "Neymar (57 assist)", "record_titoli": "Dani Alves (43 titoli)",
            "giovane_esordio": "Pelé (16 anni, 8 mesi)", "anziano_giocato": "Thiago Silva (38 anni)"
        },
        "Francia": {
            "avatar_color": "#002395", "text_color": "#ffffff", "bandiera": "🇫🇷",
            "divisa": "Maglia Blu scuro, dettagli Rossi",
            "partite": 73, "vittorie": 39,
            "stadi_famosi": ["Stade de France (Parigi)", "Parco dei Principi"],
            "ranking_nazionale": 3,
            "scontri_diretti": {"Argentina": "3V - 3N - 6P", "Brasile": "5V - 4N - 7P", "USA": "3V - 1N - 0P"},
            "record_gol": "Olivier Giroud (57 gol)", "record_presenze": "Hugo Lloris (145 presenze)",
            "record_assist": "Antoine Griezmann (38 assist)", "record_titoli": "Karim Benzema (33 titoli)",
            "giovane_esordio": "Eduardo Camavinga (17 anni, 9 mesi)", "anziano_giocato": "Lilian Thuram (36 anni)"
        },
        "Stati Uniti": {
            "avatar_color": "#0A2342", "text_color": "#ffffff", "bandiera": "🇺🇸",
            "divisa": "Maglia Bianca con inserti Rossi/Blu",
            "partite": 37, "vittorie": 9,
            "stadi_famosi": ["SoFi Stadium (Los Angeles)", "MetLife Stadium (NY)"],
            "ranking_nazionale": 4,
            "scontri_diretti": {"Argentina": "2V - 1N - 4P", "Brasile": "1V - 0N - 18P", "Francia": "0V - 1N - 3P"},
            "record_gol": "Clint Dempsey / Landon Donovan (57 gol)", "record_presenze": "Cobi Jones (164 presenze)",
            "record_assist": "Landon Donovan (58 assist)", "record_titoli": "Christian Pulisic (6 titoli)",
            "giovane_esordio": "Freddy Adu (16 anni, 234 giorni)", "anziano_giocato": "Tim Howard (38 anni)"
        }
    }

# Caricamento dei dati
teams = load_teams_data()

# --- INTERFACCIA STREAMLIT ---
st.title("⚽ Dashboard Osservatore Tecnico - Mondiali 2026")
st.write("Analisi approfondita delle nazionali partecipanti, statistiche storiche e record dei giocatori.")

st.sidebar.header("Filtri di Selezione")
selected_team_name = st.sidebar.selectbox("Seleziona una Nazionale da analizzare:", list(teams.keys()))

team_data = teams[selected_team_name]

# --- SEZIONE AVATAR E INFO GENERALI ---
col1, col2 = st.columns([1, 3])

with col1:
    # Generazione Avatar Dinamico basato sui colori sociali della nazione
    avatar_html = f"""
    <div style="
        background-color: {team_data['avatar_color']};
        border: 4px solid {team_data['text_color']};
        border-radius: 20px;
        padding: 30px;
        text-align: center;
        box-shadow: 2px 2px 10px rgba(0,0,0,0.1);
    ">
        <span style="font-size: 50px;">{team_data['bandiera']}</span>
        <h3 style="color: {team_data['text_color']}; margin-top: 10px;">{selected_team_name.upper()}</h3>
        <p style="color: {team_data['text_color']}; font-size: 0.9em; font-weight: bold;">Divisa: {team_data['divisa']}</p>
    </div>
    """
    st.markdown(avatar_html, unsafe_allowed_html=True)

with col2:
    st.subheader(f"Profilo Generale: {selected_team_name}")
    
    # Metriche principali
    m1, m2, m3 = st.columns(3)
    m1.metric("Partite Giocate nei Mondiali", team_data["partite"])
    m2.metric("Vittorie Totali", team_data["vittorie"])
    m3.metric("Posizione Ranking Interno", f"#{team_data['ranking_nazionale']}")

---

# --- ACCOPPIAMENTI E SCONTRI DIRETTI ---
st.write("### ⚔️ Scontri Diretti Storici (Head-to-Head)")
h2h_data = team_data["scontri_diretti"]
h2h_df = pd.DataFrame(list(h2h_data.items()), columns=["Avversario", "Bilancio Storico (V - N - P)"])
st.table(h2h_df)

---

# --- GIOCATORI DA RECORD ---
st.write("### 🥇 Giocatori Recordman della Nazionale")

rec1, rec2, rec3, rec4 = st.columns(4)
with rec1:
    st.info(f"⚽ **Miglior Marcatore**\n\n{team_data['record_gol']}")
with rec2:
    st.info(f"🏃 **Più Presenze**\n\n{team_data['record_presenze']}")
with rec3:
    st.info(f"🎯 **Più Assist**\n\n{team_data['record_assist']}")
with rec4:
    st.info(f"🏆 **Più Titoli (Club + Naz.)**\n\n{team_data['record_titoli']}")

# --- ANAGRAFICA RECORMAN ---
st.write("#### ⏳ Record di Età all'Esordio e in Campo")
eta1, eta2 = st.columns(2)
eta1.warning(f"👶 **Esordiente più giovane:** {team_data['giovane_esordio']}")
eta2.success(f"🧓 **Giocatore più anziano:** {team_data['anziano_giocato']}")

---

# --- STADI E INFRASTRUTTURE ---
st.write("### 🏟️ Stadi Iconici ed Infrastrutture Nazionali")
for stadio in team_data["stadi_famosi"]:
    st.markdown(f"- *{stadio}*")