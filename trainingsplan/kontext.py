"""Kontext aus intervals.icu: Einstiegsnotiz und Kaltstart-Ausgabe.

Alles Wissen über den Athleten steht in intervals.icu (Profil-Notizen, Phasen, Wochenziele, Rennen, Bibliothek,
Wellness-Kommentare). `python -m trainingsplan kontext` stellt es ohne Chat-Verlauf zusammen; die Einstiegsnotiz
"00 START HIER" erklärt, wo was steht und wie gearbeitet wird.
"""

from __future__ import annotations

from datetime import date, timedelta

START_NOTIZ = """00 START HIER (Stand 14.11.2026). Wer den Athleten coacht, liest zuerst diese Notiz, dann Profil 1 bis 6, dann die aktuelle Phase und die Woche.

WO STEHT WAS (alles in intervals.icu)
- Profil 1-6 (11.-13.11.): Kennwerte, Historie, Verfügbarkeit, Ausrüstung, Ziele, Ernährung, Supplements, Erholung, Offene Punkte, Verlauf, Entscheidungen, Pace-Zonen, Werkzeuge.
- Phasen als Zeitspannen im Kalender: Phase 0 bis 4, Taper und Höchstform, Spätsaison. Dazu am 23.11.: Wochenstruktur und Kontrolle, Krafttraining Kraftraum, Stabi und Fußkraft (Fr abend, Stufen 1-3), Rad-Intervalle, Koppeltraining, Mittwochs-Intervalle Lauf.
- Wochenziele: TARGET-Einträge pro Sportart (Rad, Lauf, Schwimmen, Sonstiges) für jede Woche bis 06.09.2027. Übersicht Woche für Woche: Notiz 'Saisonübersicht: Woche für Woche'.
- Ziele und Stand der Analyse: Notiz 'DM-Zeitziele und Zwischenziele' (08.08.2027) mit Zeitzielen 25/60/40 min und Zwischenzielen; Profil 6 Abschnitt ANALYSE 13./14.11. mit den Planbefunden.
- Rennen: RACE-Einträge (DM Kurzdistanz 08.08.2027 mit Strecken, Zeitplan, Verpflegung und Supplements; Cottbus 12.06.2027; Hölle von Q 05.09.2027). Notizen DM-Strecke: Training abgleichen, DM Vortag, DM Renntag, Zeitfahrrad.
- Verpflegung: Notizen 'Verpflegung: Grundregeln', 'Darmtraining: Plan und Regeln' (plus Termine), 'Supplements: Plan und Regeln', 'Radrennen-Fenster 1-5'; jede Einheit mit Dauer ab 60 min hat unten einen Block 'Verpflegung'.
- Erholung: 'Sauna: Erholung und Hitzeanpassung' (05.07.), Sauna und Eis stehen im Wellness-Kommentar des Tages und als Notiz 'Sauna / Kälte'.
- Tests und Bricks: Retest-Notizen (23.01., 20.03., Zeitfahrtest 13.05., Generalprobe 10.07.), 'Koppel: Renn-Brick 1-4' und 'Koppel: Generalprobe DM'.
- Bibliothek (Workouts): 15 Ordner 01-07 Rad, 10-12 Lauf, 20 Koppel und Brick, 30 Schwimmen, 40 Kraft, 50 Rennen mit allen Einheiten des Plans.
- Hitzetraining: Notizen 'Hitzetraining Jahresplan', Phase 1-3, 'Mini-Block vor Cottbus', 'Plan für die DM' (05.-25.07.) und Wochen-Notizen; Heat-Ride auf der Rolle (Di), im Sommer Heat-Lauf. Abitur: Notizen 'Ferien und Abitur' und 'Abitur: Plananpassung (pauschal umgesetzt 15.11.)'.
- Verfügbarkeit: Notiz 'Verfügbarkeit pro Wochentag (Schulzeit)' (Zeitfenster Mo-Do, Vereinstermine) und 'Ferien Brandenburg 2026/27' plus Ferien-Spannen im Kalender. Einheiten müssen in diese Fenster passen.
- Aktivitäten und Wellness (HRV, Ruhepuls, Schlaf) kommen automatisch von Garmin/Wahoo.

ZUSAMMENARBEIT UND WERKZEUGE
- Antworten und Plan auf Deutsch. Vor jedem Schreiben erst die Vorschau (ohne --apply) zeigen, dann eintragen.
- Werkzeug: Python-Paket im GitHub-Repository kai123444/abc, neuester Stand auf Branch claude/trainingsplan-intervals-icu-o9m5be (enthält j2qi2i; eine neue Sitzung arbeitet auf dem neuesten claude/trainingsplan-* Branch weiter und trägt ihn hier ein). Aufruf: python -m trainingsplan <befehl>. Befehle: kontext (kompakter Einstieg, rund 9.000 Zeichen; kontext --profil N für ein Profil, kontext --alles für alles), analyse (Ampel aus HRV, Ruhepuls, Schlaf, Form, Last), anpassen, saison, woche, verpflegung, dm, bibliothek, stufentest, log, korrektur (Aktivität mit falscher Distanz/Zeit austauschen, Datei auch für Strava).
- Zugang: Der intervals.icu-API-Key liegt als Network Secret (Basic Auth, Benutzer API_KEY) in der Cloud-Umgebung 'abc' mit erlaubtem Host intervals.icu; im Code INTERVALS_API_KEY=proxy-injected setzen. Der Key kommt nie in Chat oder Repository.
- Datenschutz (das Repository Kai123444/abc ist öffentlich): Ins Repository dürfen Code, Planlogik, Workouts, Notiz-Texte, allgemeine Regeln, persönliche Grenzwerte als Parameter (z. B. Ampel HRV/Ruhepuls, Max-HF, Zonen) und Leistungswerte (FTP, Paces, Zeiten, Rennergebnisse, Gewicht für Verpflegungsrichtwerte). Nicht ins Repository: API-Key, E-Mail-Adressen und Gesundheitsdetails (Krankheiten, Verletzungen, Medikamente, Blutwerte, einzelne datierte HRV-, Ruhepuls- und Schlafwerte). Diese stehen nur in intervals.icu (Profil-Notizen, Wellness); der Code liest sie zur Laufzeit von dort (kontext, analyse), statt sie fest einzutragen. Begründungen im Code allgemein formulieren (z. B. 'nach einer Pause'). Wird das Repository privat, darf diese Regel gelockert werden.

REGELN
- Eigene Einträge des Athleten (DM und Hölle von Q, Vereinstraining, Schultermine, Rennen, Aktivitäten) nicht löschen oder überschreiben; Löschen und Verschieben nur auf Wunsch.
- Aufbau nach Anpassungsfähigkeit: CTL-Anstieg gestaffelt nach Fitness (Regel vom 14.11.2026): CTL unter 50 bis ca. 6 pro Woche (einmalig 7, z. B. Testwoche oder Ferienblock), CTL 50-75 bis ca. 5, über 75 bis ca. 4; höchstens 3 Aufbauwochen am Stück, nur bei grüner Ampel, Mehrlast vor allem Rad/Schwimmen locker (Details: Notiz 'Wochenstruktur und Kontrolle', 23.11.), Laufumfang höchstens +10 % pro Woche, alle 4 Wochen Erholungswoche. Ampel: Gelb bei HRV 7-Tage-Mittel unter ca. 78 oder Ruhepuls über ca. 51 (Umfang -15 %), Rot bei HRV unter ca. 68 oder Ruhepuls über ca. 54 (Intensität streichen). Sauna und Eisbad vorher eintragen, die Morgenwerte danach werden eingeordnet.
- Bei Änderungen erst Optionen abwägen statt streichen: Einheiten verschieben oder tauschen (Tag, Reihenfolge, in eine andere Einheit integrieren, z. B. Sweet Spot in die lange Fahrt), die Wochenbalance der Sportarten halten, die Variante mit der besten Trainingswirkung wählen und kurz begründen. Streichen nur, wenn keine sinnvolle Verschiebung möglich ist. Im Kalender steht immer der aktuelle Plan: verschobene oder gestrichene Einheiten werden verschoben bzw. gelöscht, nicht nur umbenannt.
- Nach Tests Schwellen und Zonen aktualisieren, dann Paces und Prozente der Workouts prüfen.
- Neue Einheiten immer mit Verpflegungsblock und dem Feld 'Kohlenhydrate pro Stunde' (carbs_per_hour, aus dem Block: verpflegung.ergaenze bzw. python -m trainingsplan verpflegung --horizont 330 --apply), Intervalle nach Leistung (% FTP), 'm' = Minuten und 'mtr' = Meter in der Workout-Syntax von intervals.icu.
- Laufen nach Leistung (Garmin, Wunsch 05.12.): Lauf-Schwelle 380 W (aus eigenen Läufen: ca. 98,5 W pro m/s, Schwellenpace 4:17/km), Leistungszonen wie Pace-Zonen. Lockere Läufe, Grundlage, Hügel und Koppelläufe nach Leistung (locker 255-285 W, Grundlage 280-310 W, laufleistung.umstellen), Puls bleibt Obergrenze; Bahnintervalle, Tempo- und Rennabschnitte nach Pace; Laufband und Halle ohne Leistung. Belastung (load_order) weiter nach Pace. Schwelle nach jedem Lauftest neu bestimmen (Leistung/Geschwindigkeit draußen).
- Mehr Erholung in der Anfangszeit (Wunsch 10.12.): bis Ende Grundlage I (24.01.) Sweet Spot in die lange Samstagsfahrt (2x15-2x20 in der 2. Stunde) statt am Do, Do nur Rad locker/Grundlage + Vereinsschwimmen, Kraft-Ergänzung Beine am Do pausiert; höchstens drei fordernde Tage pro Woche mit Abstand (Mo Kraft Beine, Mi Bahn, Sa lang mit Sweet Spot; So Koppel locker). Wochenziele 14.12. 480, 28.12. 520, 04.01. 560, 11.01. 600 (statt 550/590/610/620). Subjektive Erschöpfung zählt wie gelbe Werte: harte Einheit dann streichen oder integrieren, nicht durchziehen.
- Erholung vorgezogen (16.12.): Erholung Sa 19.-Fr 25.12. (Wochenziel 14.12. 360, 21.12. 485), Ferien ab Sa 26.12. für Belastung. Lange Fahrten (Kai kann 4-5 h, 16.12.): stufenweise statt Sprung, +30-45 min pro Woche: 26.12. 3 h, im Ferienblock einmal 3:30 h und am Ende 4 h (überwiegend Grundlage, Sweet Spot 2x20 eingebaut, Darmtraining mit derselben Rate). 4:30-5 h erst in den Osterferien (Trainingslager-Block) oder vor dem Radrennen-Fenster, nicht im Schulalltag. Mehr als 4 h bringen für die Kurzdistanz wenig Zusatznutzen, kosten aber Erholung (Lauf ist der Engpass).

NEUE SITZUNG OHNE CHAT-VERLAUF
1. python -m trainingsplan kontext (Umgebung abc, INTERVALS_API_KEY=proxy-injected) lesen, bei Bedarf --profil N oder --alles.
2. Profil 5 (Offene Punkte) und Profil 6 (Verlauf, Analyse, Entscheidungen) sind der aktuelle Stand; dort steht, was als Nächstes ansteht.
3. Nach jeder Arbeit Profil 6 (VERLAUF/ENTSCHEIDUNGEN) und Profil 5 nachziehen, damit die nächste Sitzung ohne Kontext weitermachen kann."""


def kontext_text(client, heute: date, alles: bool = False, profil: int | None = None) -> str:
    """Kompakter Einstieg (Standard): Einstiegsnotiz, Profil 6 (Verlauf), Phase, Woche, Rennen, Wellness.
    `profil=N` gibt nur Profil N aus, `alles=True` alle Profile und die Bibliothek."""
    noten = client.events(date(2026, 1, 1), date(2027, 12, 31), category="NOTE")
    profile = {int(n["external_id"].split("-")[1]): n for n in noten
               if (n.get("external_id") or "").startswith("profil-") and n["external_id"].split("-")[1].isdigit()}
    if profil is not None:
        n = profile.get(profil)
        return f"## {n['name']}\n{n.get('description') or ''}" if n else f"Profil {profil} nicht gefunden (vorhanden: {sorted(profile)})"
    a = client.athlete()
    z: list[str] = ["# Kontext aus intervals.icu", ""]
    z.append(f"Athlet: {a.get('name')}, {a.get('city')}, {a.get('icu_weight')} kg")
    for st in a.get("sportSettings", []):
        z.append(f"- {', '.join(st.get('types', [])[:1])}: FTP {st.get('ftp')}, LTHR {st.get('lthr')}, Max-HF {st.get('max_hr')}, "
                 f"Schwellen-Pace {st.get('threshold_pace')}")
    if 0 in profile:
        z += ["", "## " + profile[0]["name"], profile[0].get("description") or ""]
    for k in sorted(profile):
        if k == 0 or not (alles or k == 6):
            continue
        z += ["", "## " + profile[k]["name"], profile[k].get("description") or ""]
    if not alles:
        z += ["", "Weitere Details: python -m trainingsplan kontext --profil N (Profil 1 Kennwerte und Historie, 2 Verfügbarkeit, "
              "3 Ziele und Plan, 4 Ernährung und Supplements, 5 Offene Punkte) oder --alles."]
    phase = [n for n in noten if (n.get("name") or "").startswith(("Phase", "Taper", "Nach dem"))
             and n["start_date_local"][:10] <= heute.isoformat() < (n.get("end_date_local") or "9999")[:10]]
    z += ["", "## Aktuelle Phase", (phase[0]["name"] + ("\n" + (phase[0].get("description") or "") if alles else "")) if phase else "keine Phase im Kalender"]
    mo = heute - timedelta(days=heute.weekday())
    woche = client.events(mo, mo + timedelta(days=6), category="WORKOUT,TARGET")
    ziele = {e["type"]: e.get("load_target") for e in woche if e["category"] == "TARGET"}
    z += ["", f"## Woche ab {mo:%d.%m.}", f"Wochenziele (TSS): {ziele}"]
    for e in sorted((e for e in woche if e["category"] == "WORKOUT"), key=lambda e: e["start_date_local"]):
        z.append(f"- {e['start_date_local'][:10]} {e.get('type')}: {e['name']} ({round((e.get('moving_time') or 0) / 60)} min)")
    rennen = client.events(heute, heute + timedelta(days=400), category="RACE_A,RACE_B,RACE_C")
    z += ["", "## Kommende Rennen"]
    z += [f"- {r['start_date_local'][:10]} {r['category']}: {r['name']}" for r in sorted(rennen, key=lambda r: r["start_date_local"])]
    if alles:
        ordner = [f for f in client._request("GET", client._athlete("/folders")) if f["name"] != "Workouts"]
        w = client._request("GET", client._athlete("/workouts")) or []
        z += ["", f"## Bibliothek: {len(w)} Workouts in {len(ordner)} Ordnern"]
        z += [f"- {f['name']}" for f in sorted(ordner, key=lambda f: f["name"])]
    well = client.wellness(heute - timedelta(days=7), heute)
    z += ["", "## Wellness letzte 7 Tage"]
    for x in well:
        z.append(f"- {x['id']}: HRV {x.get('hrv')}, Ruhepuls {x.get('restingHR')}, Schlaf "
                 f"{round(x['sleepSecs'] / 3600, 1) if x.get('sleepSecs') else '-'} h"
                 + (f", Kommentar: {x['comments']}" if x.get("comments") else ""))
    return "\n".join(z)


def start_event() -> dict:
    return {"category": "NOTE", "name": "00 START HIER", "description": START_NOTIZ,
            "start_date_local": "2026-11-11T00:00:00", "end_date_local": "2026-11-12T00:00:00",
            "external_id": "profil-0"}


def wochen_event() -> dict:
    from . import saison
    text = saison.uebersicht_markdown()
    teil = text.split("## Woche für Woche", 1)[1].split("## Rennkalender", 1)[0].strip()
    return {"category": "NOTE", "name": "Saisonübersicht: Woche für Woche",
            "description": "Saisonübersicht bis zur DM (08.08.2027), Wochenziele in TSS und grobe Stunden, CTL/Form laut "
                           "Simulation:\n" + teil,
            "start_date_local": "2026-11-11T00:00:00", "end_date_local": "2026-11-12T00:00:00",
            "external_id": "saison-woche-fuer-woche"}
