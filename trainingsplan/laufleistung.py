"""Laufen nach Leistung (Garmin-Laufleistung vom Handgelenk).

Schwelle aus den eigenen Läufen: draußen gilt ca. 98,5 W pro m/s, Schwellenpace 4:17/km (3,89 m/s) -> ca. 380 W.
Laufband und Halle liefern keine verlässliche Leistung. Regel: lockere und Grundlagenläufe, Hügel und Koppelläufe
nach Leistung; Bahnintervalle, Tempo- und Rennabschnitte nach Pace; der Puls bleibt bei lockeren Läufen Obergrenze.
"""
from __future__ import annotations

import re

SCHWELLE_W = 380
W_PRO_MS = 98.5
LOCKER = (255, 285)      # Zone 1 bis untere Zone 2
GRUNDLAGE = (280, 310)   # Zone 2 (74-82 % der Schwelle)
HINWEIS = ("Ziel nach Laufleistung (Garmin, Schwelle 380 W): bergauf Leistung halten und langsamer werden, "
           "bergab locker; der Puls bleibt Obergrenze.")

_SCHRITT = re.compile(r"^- (\d+)m (\d):(\d\d)(?:-\d:\d\d)?/km Pace$", re.M)


def leistung(pace_s_pro_km: float) -> int:
    """Leistung in W für eine Pace auf flacher Strecke."""
    return round(W_PRO_MS * 1000 / pace_s_pro_km)


def umstellen(beschreibung: str, min_minuten: int = 8) -> str:
    """Gleichmäßige lockere Schritte (ab min_minuten, Pace 5:30/km oder langsamer, bei Bereichen zählt die schnellere
    Grenze) auf Leistungsziele umstellen."""
    def ersetze(m: re.Match) -> str:
        minuten, pace = int(m.group(1)), int(m.group(2)) * 60 + int(m.group(3))
        if minuten < min_minuten or pace < 330:
            return m.group(0)
        lo, hi = LOCKER if pace >= 380 else GRUNDLAGE
        return f"- {minuten}m {lo}-{hi}w"

    neu = _SCHRITT.sub(ersetze, beschreibung)
    if neu != beschreibung and HINWEIS not in neu:
        neu = f"{HINWEIS}\n{neu}"
    return neu
