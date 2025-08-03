# 📘 EP-Zuordnung – Streamlit App

Diese App automatisiert die Zuordnung von technischen Anlagen aus einer Kundendatei zu passenden Artikelnummern aus einem EP-Katalog. Ziel ist eine intelligente Unterstützung der Zuordnung mithilfe moderner Matching-Algorithmen.

## 🎯 Ziel der App
- 🔎 Technische Anlagen (EQ-Bezeichnungen) in der Kundendatei identifizieren
- 🔗 Automatische Zuordnung zu passenden EP-Katalogartikeln
- 🧠 Kombination aus Fuzzy Matching und Semantik-Erkennung
- 💾 Ergebnisse speichern und analysieren

## 🧰 Technologien
| Komponente            | Beschreibung                                    |
|----------------------|-------------------------------------------------|
| Python               | Programmiersprache                               |
| Streamlit            | Für die Web-Oberfläche                          |
| Pandas               | Datenverarbeitung                               |
| RapidFuzz            | Schnelles Fuzzy Matching                        |
| Sentence Transformers| Semantisches Matching mit LLM (MiniLM)           |
| Excel                | Export der Zuordnungsergebnisse                 |

## 📂 Projektstruktur
```
AIS-Projekt/
├── app.py                         # Streamlit Anwendung
├── data/
│   ├── Kundendatei.xlsx           # Kundendaten (technische Anlagen)
│   └── EP_Katalog.xlsx            # EP-Katalog mit Artikelnummern
├── zuordnung_ergebnis.xlsx        # Generierte Zuordnungen (Output)
├── requirements.txt               # Python-Abhängigkeiten
├── README.md                      # Diese Datei
```

## ⚙️ Installation & Start
1. Repository klonen
   ```bash
   git clone <dein-repo-url>
   cd AIS-Projekt
   ```
2. Virtuelle Umgebung (optional, empfohlen)
   ```bash
   python -m venv venv
   venv\Scripts\activate   # Windows
   source venv/bin/activate  # Mac/Linux
   ```
3. Abhängigkeiten installieren
   ```bash
   pip install -r requirements.txt
   ```
4. App starten
   ```bash
   streamlit run app.py
   ```

## 🧠 Matching-Strategie
- Kombination aus EQ-Klasse & EQ-Bezeichnung
- Fuzzy Matching (RapidFuzz) → schnelle Ähnlichkeitsbewertung
- Wenn Score < 75 % → semantisches Matching via Sentence Transformers (MiniLM)
- Artikelnummer & Bezeichnung werden zugeordnet

## 📥 Ergebnis
Die App erzeugt eine Datei `zuordnung_ergebnis.xlsx` mit:
- Gebäude-ID (WirtEinh)
- EQ-Klasse & EQ-Bezeichnung
- EP-Vorschlag & Artikelnummer
- Score (Vertrauensniveau)

## 💡 Beispiel-Anwendungsfall
- Projektleiter lädt Kundendatei und Katalog hoch
- App analysiert jede Anlage
- Vorschläge können geprüft, kommentiert oder direkt übernommen werden

## 🙋‍♂️ Kontakt & Hinweise
Diese App ist Teil einer technischen KI-Fallstudie zur intelligenten Bauprojektanalyse.
