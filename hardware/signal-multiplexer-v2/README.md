# Signal-Multiplexer v2 (Floronics)

Eigene Neuentwicklung für den ProBoter-Nachbau. Stand: 23.12.2026.

**Status:** Das Konzept ist fertig. Schaltplan, Layout und Firmware gibt es noch nicht. Alle Werte im Konzept sind berechnet und nicht getestet.

Die Originalplatine von SCHUTZWERK (Gerber 1.1) liegt in `../signal-multiplexer/`. Dieser Ordner bleibt unverändert.

## Was die Platine tut

- Sie schaltet 4 Prüfspitzen auf Oszilloskop, Multimeter, Signalgenerator oder eine Durchgangsprüfung.
- Sie schaltet 2 Versorgungspfade vom Labornetzteil zum Prüfling und 1 Pfad vom Prüfling zur elektronischen Last.
- Sie misst in beiden Versorgungspfaden den Einschaltstrom (zum Oszilloskop) und den Ruhestrom (zum Multimeter).
- Ein Rechner steuert sie über LAN mit Textbefehlen.

![Blockbild](blockbild.png)

## Dateien

| Datei | Inhalt |
|---|---|
| [konzept.md](konzept.md) | Aufbau, Anforderungen mit ID und Stufe (MUSS, SOLL), Bauteilvorschläge, Fehlerliste des Originals, Abnahmetests, Kostenschätzung, offene Punkte |
| [blockbild.png](blockbild.png) | Blockbild der Signalpfade und der Leistungszone |

## Geplante Ordner

| Ordner | Inhalt |
|---|---|
| `hardware/` | KiCad-Projekt `mux-v2` mit Schaltplan, Layout und Fertigungsdaten |
| `firmware/` | Firmware für den Raspberry Pi Pico 2 |

## Reihenfolge für den Entwurf in KiCad

1. Lies `konzept.md` ganz. Die Anforderungen im Abschnitt „Anforderungen für KiCad“ gelten für Schaltplan und Layout.
2. Kläre die offenen Punkte im Konzept, bevor du die Leistungszone zeichnest. Sie betreffen den Pufferkondensator und den Halbleiterschalter.
3. Miss Pinbelegung und Maße des gekauften LAN-Moduls nach. Der Shop veröffentlicht sie nicht.
4. Zeichne den Schaltplan in Blättern: Signalpfad (4-mal), Leistungszone mit Messblock (2-mal), Steuerung, Versorgung.
5. Prüfe den Schaltplan gegen jede Anforderung mit Stufe MUSS. Nenne die ID der Anforderung im Schaltplan als Textnotiz.
6. Zeichne das Layout erst danach. Halte SGND und PGND getrennt, wie im Konzept beschrieben.
7. Führe nach der Fertigung die Abnahmetests aus dem Konzept aus.

Markiere jede Abweichung vom Konzept im Schaltplan und in `konzept.md` als „ABWEICHUNG“.
