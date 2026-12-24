# Inbetriebnahme mux-v2

Alle Messungen von der Unterseite. Ablauf in dieser Reihenfolge, jeder Schritt muss bestanden sein. Abbruchkriterien stehen in `../Teststrategy.md`.

1. **Platine erfassen:** Revision und JLCPCB-Seriennummer notieren, Ordner in `test_results/` mit `New-TestRun.ps1` anlegen.
2. **Sichtprüfung ohne Spannung:** Polung von C601, C701, C902, C904, C906 und aller Dioden, Lage von U901, Polung der XT30- und XT60-Stecker gegen das Kabel mit dem Durchgangsprüfer (Minus liegt an der abgeschrägten Seite). Widerstand gegen den jeweiligen Bezug: TP902–TP904, TP903–TP904, TP1001–TP904, TP901–TP905 je über 100 Ω. TP605–TP904 = 10 kΩ. TP905–TP904 über 10 MΩ. Der Lötjumper JP801 ist offen.
3. **Erste Spannung ohne Pico:** 24 V mit Strombegrenzung 200 mA, Not-Halt-Schleife an J902 offen. TP902 = 5,0 V ± 2 %, TP903 unter 0,5 V. Danach J902 brücken: TP903 = 5,0 V, kein Relais zieht an, TP1002 = 5 V (T01, T02).
4. **Eingangsbereich:** T01 bei 22, 24 und 28 V wiederholen.
5. **Pico stecken, Firmware laden:** TP1001, TP504 und TP1201 = 3,3 V, TP1202 = 1,2 V. Beim Flashen und Reset schaltet kein Relais (T02).
6. **Treiberkette:** T04, danach jedes Relais einzeln schalten und am Kontakt nachmessen.
7. **Not-Halt:** T03 mit laufender und mit angehaltener Firmware. T05 mit gezogenem Netzwerkkabel.
8. **Signalpfade:** T06, T07, T08, T17, T18, T16.
9. **Überlast am Durchgangstest:** T09, zuerst Prüfspitze 1. Liegt der Strom warm über 19 mA, R102 bis R402 auf 130 Ω ändern. Die Lage dieser Widerstände steht in der Bestückungszeichnung des Fertigungspakets, R102, R202 und R402 sind auf der Platine nicht beschriftet.
10. **Leistungspfade:** T13 ohne Last, dann T10 mit 1 A und 5 A, T14, T11, T12 mit 0,6 A, dann 2 A.
11. **Erwärmung:** T15 mit 8 A über 30 min, direkt danach T21 (K801 warm), T22 vor T15, PSU-A mit 5 A über 30 min. Danach T23 (Wandler U901).
12. **Isolation und Dauerlauf:** T19, T20, danach 24 h Dauerlauf mit 1000 Schaltspielen je Relais.
