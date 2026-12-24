# Einordnung der Platine (Entwurf)

Stand 24.12.2026. **Von Luis bestätigt am 24.12.2026:** nur eigenes Labor, EMV-Klasse A, Umgebung bis 40 °C. Die Platine ist ein Teil des ProBoter-Aufbaus für das eigene Labor. Sie wird nicht verkauft und nicht an andere abgegeben.

| Thema | Einordnung | Folge für den Entwurf |
|---|---|---|
| Inverkehrbringen | Nein. Kein eigenes Produkt, sondern Laborausrüstung für den eigenen Gebrauch. | Keine CE-Kennzeichnung auf der Platine. Eine spätere Abgabe an andere öffnet diese Einordnung neu. |
| Niederspannungsrichtlinie | Höchstens 30 V DC im Betrieb, unter 75 V DC | nicht anwendbar |
| EMV | Kein Nachweis geplant | Eingangsfilter, Schirmanbindung, durchgehende GND-Lage und Schutz an den Anschlüssen als Entwurfsziel |
| Funk | Der Pico 2 H hat kein Funkmodul | nicht anwendbar |
| RoHS | Nur RoHS-konforme Teile bestellen | Status je Bauteil in der Stückliste |
| Elektrische Sicherheit | Schutzkleinspannung, aber bis 8 A und 1000 µF/50 V | Sicherung je Pfad, Entladewiderstand, Not-Halt, Verpolschutz |
| Brandschutz | Leistungspfad bis 8 A | Kupferquerschnitt für höchstens 20 K Erwärmung, Leiterplatte UL 94 V-0 |

## Ergänzungen aus REVIEW-ARCH-01 (F5)

1. Die Platine ist Teil des ProBoter. Die Bewertung der Maschine mit ihren Achsen liegt auf Geräteebene und ist hier ausgeklammert.
2. Der Not-Halt der Platine ist eine Funktionsabschaltung ohne Sicherheitsnachweis. Nach dem Lösen zieht kein Relais von selbst an (Speicher U1006).
3. Das 24-V-Netzteil und alle Laborgeräte müssen SELV oder PELV liefern. An allen Buchsen steht „max. 30 V".
4. Offen: Der Eigengebrauch befreit nicht sicher von den EMV-Schutzanforderungen bei der Inbetriebnahme.
