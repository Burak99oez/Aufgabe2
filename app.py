import streamlit as st
import pandas as pd
from rapidfuzz import process, fuzz
from sentence_transformers import SentenceTransformer, util

# Titel & Beschreibung
st.set_page_config(page_title="EP-Zuordnung", layout="wide")
st.title("🔗 Automatische EP-Zuordnung")
st.markdown("""
Diese App weist jeder technischen Anlage aus der Kundendatei die **wahrscheinlich passende Artikelnummer** aus dem EP-Katalog zu. 
Dabei wird ein **kombinierter Matching-Ansatz** aus String-Ähnlichkeit (RapidFuzz) und semantischem Verständnis (LLM via Sentence Transformers) verwendet.
""")

# Daten laden (lokal aus Projektverzeichnis)
kundendatei_path = "data/Kundendatei.xlsx"
ep_katalog_path = "data/EP_Katalog.xlsx"

@st.cache_data
def lade_daten():
    df_kunde = pd.read_excel(kundendatei_path, sheet_name="Kundenobjekte")
    df_ep = pd.read_excel(ep_katalog_path, sheet_name="EP Liste")
    return df_kunde, df_ep

df_kunde, df_ep = lade_daten()

# Modell vorbereiten
@st.cache_resource
def lade_modell():
    return SentenceTransformer("all-MiniLM-L6-v2")

model = lade_modell()

# Vorverarbeitung
st.subheader("📋 Übersicht Kundendaten")
df_kunde["kombiniert"] = df_kunde["EQ-Klasse-Bezeichnung"].fillna("") + " " + df_kunde["EQ-Bezeichnung"].fillna("")
st.dataframe(df_kunde[["WirtEinh", "EQ-Klasse-Bezeichnung", "EQ-Bezeichnung"]].head(10), use_container_width=True)

# Button: EP-Zuordnung starten
if st.button("🚀 Starte automatische Zuordnung"):
    with st.spinner("Berechne beste Übereinstimmungen ..."):
        ep_liste = df_ep["Kurztext / Bezeichnung"].fillna('').tolist()
        ep_embeddings = model.encode(ep_liste, convert_to_tensor=True)

        zuordnungen = []
        for _, row in df_kunde.iterrows():
            text = row["kombiniert"]

            best_match = process.extractOne(text, ep_liste, scorer=fuzz.WRatio)
            matched_text, score, index = best_match
            artikelnummer = df_ep.iloc[index]["Artikelnummer"]

            if score < 75:
                query_embedding = model.encode(text, convert_to_tensor=True)
                cosine_scores = util.cos_sim(query_embedding, ep_embeddings)[0]
                best_idx = cosine_scores.argmax().item()
                matched_text = ep_liste[best_idx]
                artikelnummer = df_ep.iloc[best_idx]["Artikelnummer"]
                score = round(cosine_scores[best_idx].item() * 100, 2)

            zuordnungen.append({
                "WirtEinh": row.get("WirtEinh", ""),
                "EQ-Klasse-Bezeichnung": row["EQ-Klasse-Bezeichnung"],
                "EQ-Bezeichnung": row["EQ-Bezeichnung"],
                "Kombinierter Text": text,
                "EP-Bezeichnung (Vorschlag)": matched_text,
                "Ähnlichkeits-Score": score,
                "Artikelnummer (Vorschlag)": artikelnummer
            })

        df_result = pd.DataFrame(zuordnungen)
        st.success("Zuordnung abgeschlossen!")
        st.dataframe(df_result.head(50), use_container_width=True)

        # Export
        with pd.ExcelWriter("zuordnung_ergebnis.xlsx", engine="openpyxl") as writer:
            df_result.to_excel(writer, index=False, sheet_name="Zuordnung")
        st.download_button("📥 Ergebnis herunterladen", data=open("zuordnung_ergebnis.xlsx", "rb"), file_name="zuordnung_ergebnis.xlsx")
