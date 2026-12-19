# BKoAb · DOC-001 · Plan 001
Freigabe: Nutzer · 2026-12-19 · Plan 001 einschließlich günstiger Ausführung und gemeinsamer AGENTS.md
Zielbranch: main

## Ziel und Grenzen
Jede Runde erhält zwei überprüfbare Merges. Diese Runde regelt Dokumentation und Agentenarbeit. Produktfunktionen und Deployment-Einstellungen bleiben außerhalb des Auftrags.

## Arbeit und Abnahme
1. Plan, Roadmap und Changelog mit Herkunftsnachweis mergen. Vor dem zweiten Schritt den Merge im Zielbranch prüfen.
2. AGENTS.md als gemeinsame Quelle einrichten. Bestehende Spezialregeln erhalten, vorhandene Claude-Einstiege darauf verweisen. Astra Medium definiert Tests und gibt den Merge frei. Günstige Agenten oder Skripte führen Tests und Git-Schritte aus.
3. Prüfskript mit gültigen und fehlerhaften Fassungen testen. Fehlende Freigabe, fehlende Dokumente, abweichende aktuelle und geänderte alte Versionen müssen auffallen.
4. Ergebnis und Restpunkte in allen drei Ordnern festhalten. Zusammen mit den Regeln mergen und im Zielbranch nachprüfen.

Risiken sind konkurrierende Änderungen und verlorene Altstände. Vor dem Merge den Basisstand vergleichen, ältere Fassungen erhalten. [Vorgeschichte](Vorgeschichte.md).

## Ergebnis
Der Plan wurde mit `24e1dc051b27cd50ea519a69944ad4bc3f682b17` in den Zielbranch aufgenommen. Gemeinsame Regeln und Dokumentprüfung sind umgesetzt. Produktfunktionen bleiben unverändert.

Der Test im temporären Git-Repository akzeptierte beide gültigen Phasen. Fehlender Freigabevermerk, Code im Plan, geändertes Archiv, fehlende Fassung und abweichende aktuelle Datei wurden abgewiesen. Die tatsächliche Zustimmung bleibt manuell zu prüfen.

Offen bis zum Abschluss der Runde ist die Kontrolle des zweiten Merges im Zielbranch. Der Nachweis erfolgt im Projektchat. Keine Änderung des Produktumfangs.
