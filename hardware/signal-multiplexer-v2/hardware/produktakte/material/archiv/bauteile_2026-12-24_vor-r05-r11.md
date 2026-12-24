# Materialstatus der BOM

Stand 24.12.2026. Quellen: DigiKey, Mouser und die Datenblätter der Hersteller. Gezählt sind nur Treffer mit gleicher Teilenummer **und** gleichem Hersteller.

**Ergebnis:** 67 von 96 Bauteiltypen sind laut DigiKey oder Mouser RoHS-konform, 27 davon mit Ausnahme. Bei 15 weiteren steht RoHS im Datenblatt des Herstellers. 14 sind unbekannt. Einen Widerspruch gibt es nicht.

**Berichtigung:** Die Fassung davor ([Archiv](archiv/bauteile_2026-12-24_112353.md)) nannte 74 konforme Teile und einen Widerspruch beim 0603B103K500NT. Beides war falsch. `bom_compliance.py` vergleicht nur die Teilenummer, nicht den Hersteller. Bei neun als konform oder widersprüchlich geführten Teilen gehörte die Angabe zu einem anderen Hersteller, zum Beispiel zu Knowles Novacap statt Fenghua (0603B103K500NT, 1206B102K202NT). Die SS54 von MDD ist umgekehrt bei DigiKey als konform geführt. Auch die Einträge „REACH Affected" bei SMCJ12A, SMCJ33A und S10MC galten für andere Hersteller.

Angaben von Distributoren und Zeichen im Datenblatt sind ein **Startpunkt**, kein Nachweis nach EN IEC 63000.

| MPN | Hersteller | Refs | RoHS | Beleg | REACH | Material_Risiko |
|---|---|---|---|---|---|---|
| 0603B103K500NT | FH Guangdong Fenghua Advanced Tech | C1008, C1009, C102, C1204, C1212, C202, C302, C402 | unbekannt | — | unbekannt | niedrig |
| 0603B682K500NT | FH Guangdong Fenghua Advanced Tech | C1213, C1214 | unbekannt | — | unbekannt | niedrig |
| 1206B102K202NT | FH Guangdong Fenghua Advanced Tech | C1215 | unbekannt | — | unbekannt | niedrig |
| 1206B222K202NT | FH Guangdong Fenghua Advanced Tech | C905 | unbekannt | — | unbekannt | niedrig |
| 1N4148W | ST Semtech | D609, D610, D611, D613, D709, D710, D711, D713, D803 | unbekannt | — | unbekannt | niedrig |
| B0512S-1WR3 | EVISUN | U602, U702 | unbekannt | — | unbekannt | niedrig |
| HR911105A | HANRUN Zhongshan HanRun Elec | J1201 | unbekannt | — | unbekannt | mittel (Beschichtung, Kunststoff, Flammschutz) |
| RVT50V100M6X8 | jieerrui | C902 | unbekannt | — | unbekannt | niedrig |
| TS-1187A-B-A-B | XKB Connection | SW1001 | unbekannt | — | unbekannt | mittel (Beschichtung, Kunststoff, Flammschutz) |
| WJ500V-5.08-04P-14-00A | Ningbo Kangnex Elec | J501 | unbekannt | — | unbekannt | mittel (Beschichtung, Kunststoff, Flammschutz) |
| WJ500V-5.08-2P | Ningbo Kangnex Elec | J502, J602, J702, J901, J902 | unbekannt | — | unbekannt | mittel (Beschichtung, Kunststoff, Flammschutz) |
| XH-4A | BOOMELE Boom Precision Elec | J103, J203, J303, J403 | unbekannt | — | unbekannt | mittel (Beschichtung, Kunststoff, Flammschutz) |
| XT30UPB-F30.G.Y | Changzhou Amass Elec | J603, J703, J802 | unbekannt | — | unbekannt | mittel (Beschichtung, Kunststoff, Flammschutz) |
| ZX-PM2.54-1-20PY | Megastar | J1001, J1002 | unbekannt | — | unbekannt | mittel (Beschichtung, Kunststoff, Flammschutz) |
| 24E1630A | Shenzhen lanson Elec | F601 | laut Datenblatt | Datenblatt: 24E RoHS Compliant | unbekannt | mittel (Draht, Beschichtung, Verguss) |
| BWSMA-KWE-Z001 | BAT WIRELESS | J101, J102, J201, J202, J301, J302, J401, J402, J503 | laut Datenblatt | Datenblatt: RoHS & REACH | unbekannt | mittel (Beschichtung, Kunststoff, Flammschutz) |
| BZT52C15 | MDD Microdiode Semiconductor | D605, D606, D612, D705, D706, D712 | laut Datenblatt | Datenblatt: RoHS-Zeichen | unbekannt | niedrig |
| ERG50V1000M13X25 | jieerrui | C601, C701 | laut Datenblatt | Datenblatt: Compliant with RoHS standards | unbekannt | niedrig |
| ES1JW | hongjiacheng | D501, D502, D503, D504 | laut Datenblatt | Datenblatt: RoHS-compliant | unbekannt | niedrig |
| FXL0630-100-M | cjiang Changjiang Microelectronics Tech | L901 | laut Datenblatt | Datenblatt: RoHS compliance | unbekannt | mittel (Draht, Beschichtung, Verguss) |
| JFC2410-1200TS | Shenzhen JDT Fuse | F901 | laut Datenblatt | Datenblatt: RoHS compliant, Ausnahme für Blei | unbekannt | mittel (Draht, Beschichtung, Verguss) |
| JK-nSMD050-30 | Jinrui Electronic Materials Co | F902 | laut Datenblatt | Datenblatt: RoHS-Zeichen | unbekannt | mittel (Draht, Beschichtung, Verguss) |
| KT-0603R | Hubei KENTO Elec | D1002, D607, D608, D707, D708, D802, D905 | laut Datenblatt | Datenblatt: Meet ROHS | unbekannt | niedrig |
| RE2512F3R010 | jieerrui | R603, R703 | laut Datenblatt | Datenblatt: RoHS REACH certification | unbekannt | niedrig |
| RVT1A471M0607 | ROQANG | C906 | laut Datenblatt | Datenblatt: erfüllt RoHS (chinesisch) | unbekannt | niedrig |
| SMCJ12A | hongjiacheng | D505 | laut Datenblatt | Datenblatt: Halogen free and RoHS compliant | unbekannt | niedrig |
| SMCJ33A | Shandong Jingdao Microelectronics | D601, D602, D701, D702, D801 | laut Datenblatt | Datenblatt: Halogen free and RoHS compliant | unbekannt | niedrig |
| URB2405YMD-20WR3 | DEXU Electronics | U901 | laut Datenblatt | Datenblatt: RoHS-Zeichen | unbekannt | niedrig |
| X322525MOB4SI | YXC Crystal Oscillators | Y1201 | laut Datenblatt | Datenblatt: RoHS-Zeichen | unbekannt | niedrig |
| 045202.5MRL | Littelfuse | F701 | konform (Ausnahme) | digikey: ROHS3 Compliant; mouser: RoHS Compliant By Exemption | REACH Unaffected | mittel (Draht, Beschichtung, Verguss) |
| 0603WAF1000T5E | UNI ROYAL Uniroyal Elec | R104, R105, R204, R205, R304, R305, R404, R405 | konform (Ausnahme) | mouser: RoHS Compliant By Exemption | unbekannt | niedrig |
| 0603WAF1001T5E | UNI ROYAL Uniroyal Elec | R1001, R1014, R1015, R107, R207, R307, R407, R501, R512, R513, R609, R610, R617, R618, R709, R710, R717, R718, R801, R901 | konform (Ausnahme) | mouser: RoHS Compliant By Exemption | unbekannt | niedrig |
| 0603WAF1002T5E | UNI ROYAL Uniroyal Elec | R1009, R1010, R1012, R1016, R1017, R1020, R1021, R1022, R108, R1210, R208, R308, R408, R509, R510, R613, R713, R802 | konform (Ausnahme) | mouser: RoHS Compliant By Exemption | unbekannt | niedrig |
| 0603WAF1003T5E | UNI ROYAL Uniroyal Elec | R502, R508, R619, R719 | konform (Ausnahme) | mouser: RoHS Compliant By Exemption | unbekannt | niedrig |
| 0603WAF1004T5E | UNI ROYAL Uniroyal Elec | R1201 | konform (Ausnahme) | mouser: RoHS Compliant By Exemption | unbekannt | niedrig |
| 0603WAF100JT5E | UNI ROYAL Uniroyal Elec | R1207, R515 | konform (Ausnahme) | mouser: RoHS Compliant By Exemption | unbekannt | niedrig |
| 0603WAF1200T5E | UNI ROYAL Uniroyal Elec | R102, R202, R302, R402 | konform (Ausnahme) | mouser: RoHS Compliant By Exemption | unbekannt | niedrig |
| 0603WAF1202T5E | UNI ROYAL Uniroyal Elec | R511 | konform (Ausnahme) | mouser: RoHS Compliant By Exemption | unbekannt | niedrig |
| 0603WAF1242T5E | UNI ROYAL Uniroyal Elec | R1202 | konform (Ausnahme) | mouser: RoHS Compliant By Exemption | unbekannt | niedrig |
| 0603WAF1802T5E | UNI ROYAL Uniroyal Elec | R1011, R614, R714 | konform (Ausnahme) | mouser: RoHS Compliant By Exemption | unbekannt | niedrig |
| 0603WAF2000T5E | UNI ROYAL Uniroyal Elec | R1013 | konform (Ausnahme) | mouser: RoHS Compliant By Exemption | unbekannt | niedrig |
| 0603WAF2201T5E | UNI ROYAL Uniroyal Elec | R616, R716 | konform (Ausnahme) | mouser: RoHS Compliant By Exemption | unbekannt | niedrig |
| 0603WAF2701T5E | UNI ROYAL Uniroyal Elec | R503, R505 | konform (Ausnahme) | mouser: RoHS Compliant By Exemption | unbekannt | niedrig |
| 0603WAF3000T5E | UNI ROYAL Uniroyal Elec | R504, R506 | konform (Ausnahme) | mouser: RoHS Compliant By Exemption | unbekannt | niedrig |
| 0603WAF3300T5E | UNI ROYAL Uniroyal Elec | R1208, R1209 | konform (Ausnahme) | mouser: RoHS Compliant By Exemption | unbekannt | niedrig |
| 0603WAF3301T5E | UNI ROYAL Uniroyal Elec | R902 | konform (Ausnahme) | mouser: RoHS Compliant By Exemption | unbekannt | niedrig |
| 0603WAF330JT5E | UNI ROYAL Uniroyal Elec | R1006, R1007, R1008 | konform (Ausnahme) | mouser: RoHS Compliant By Exemption | unbekannt | niedrig |
| 0603WAF4701T5E | UNI ROYAL Uniroyal Elec | R1002, R1003, R1004, R1005, R1019, R106, R206, R306, R406, R514, R903 | konform (Ausnahme) | mouser: RoHS Compliant By Exemption | unbekannt | niedrig |
| 0603WAF499JT5E | UNI ROYAL Uniroyal Elec | R101, R1203, R1204, R1205, R1206, R201, R301, R401, R507, R604, R704 | konform (Ausnahme) | mouser: RoHS Compliant By Exemption | unbekannt | niedrig |
| 0603WAF5601T5E | UNI ROYAL Uniroyal Elec | R615, R715 | konform (Ausnahme) | mouser: RoHS Compliant By Exemption | unbekannt | niedrig |
| 0603WAF6800T5E | UNI ROYAL Uniroyal Elec | R612, R712 | konform (Ausnahme) | mouser: RoHS Compliant By Exemption | unbekannt | niedrig |
| 1206W4F1201T5E | UNI ROYAL Uniroyal Elec | R611, R711 | konform (Ausnahme) | mouser: RoHS Compliant By Exemption | unbekannt | niedrig |
| 1206W4F2401T5E | UNI ROYAL Uniroyal Elec | R601, R602, R701, R702 | konform (Ausnahme) | mouser: RoHS Compliant By Exemption | unbekannt | niedrig |
| IRFS7537TRLPBF | Infineon Technologies | Q601, Q701 | konform (Ausnahme) | digikey: ROHS3 Compliant; mouser: RoHS Compliant By Exemption | REACH Unaffected | niedrig |
| RC1206FR-0722KL | YAGEO | R103, R203, R303, R403 | konform (Ausnahme) | digikey: ROHS3 Compliant; mouser: RoHS Compliant By Exemption | REACH Unaffected | niedrig |
| RT1206BRD0710RL | YAGEO | R605, R606, R607, R608, R705, R706, R707, R708 | konform (Ausnahme) | digikey: ROHS3 Compliant; mouser: RoHS Compliant By Exemption | REACH Unaffected | niedrig |
| 0452012.MRL | Littelfuse | F801 | konform | digikey: ROHS3 Compliant; mouser: RoHS Compliant | REACH Unaffected | mittel (Draht, Beschichtung, Verguss) |
| 74AHCT125S14-13 | Diodes Incorporated | U1002 | konform | digikey: ROHS3 Compliant; mouser: RoHS Compliant | REACH Unaffected | niedrig |
| 74HC74D,653 | Nexperia | U1005, U1006 | konform | digikey: ROHS3 Compliant; mouser: RoHS Compliant | REACH Unaffected | niedrig |
| AO3400A | Alpha Omega Semicon | Q1001, Q1002, Q602, Q702 | konform | digikey: ROHS3 Compliant | REACH Unaffected | niedrig |
| BAT54S | MDD Microdiode Semiconductor | D101, D201, D301, D401 | konform | digikey: ROHS3 Compliant | REACH Unaffected | niedrig |
| BAV199LT1G | onsemi | D102, D202, D302, D402 | konform | digikey: ROHS3 Compliant; mouser: RoHS Compliant | REACH Unaffected | niedrig |
| BAV99,215 | Nexperia | D506 | konform | digikey: ROHS3 Compliant; mouser: RoHS Compliant | REACH Unaffected | niedrig |
| BSP149H6327 | Infineon Technologies | Q101, Q102, Q201, Q202, Q301, Q302, Q401, Q402 | konform | mouser: RoHS Compliant | unbekannt | niedrig |
| CC0603KRX7R9BB104 | YAGEO | C1002, C1003, C1004, C1005, C1006, C1007, C101, C1012, C103, C1101, C1102, C1103, C1104, C1105, C1106, C1205, C1206, C1207, C1208, C1209, C1216, C201, C203, C301, C303, C401, C403, C508, C510, C511, C512, C513, C515, C603, C703, C908, C910, C911 | konform | digikey: ROHS3 Compliant; mouser: RoHS Compliant | REACH Unaffected | niedrig |
| CL10A105KB8NNNC | Samsung Electro Mechanics | C1010, C1011, C506 | konform | digikey: ROHS3 Compliant; mouser: RoHS Compliant | REACH Unaffected | niedrig |
| CL10A106MA8NRNC | Samsung Electro Mechanics | C1210, C1217, C507, C509, C514 | konform | digikey: ROHS3 Compliant; mouser: RoHS Compliant | REACH Unaffected | niedrig |
| CL10A475KO8NNNC | Samsung Electro Mechanics | C1203, C604, C704 | konform | digikey: ROHS3 Compliant; mouser: RoHS Compliant | REACH Unaffected | niedrig |
| CL10B223KB8NNNC | Samsung Electro Mechanics | C1211 | konform | digikey: ROHS3 Compliant; mouser: RoHS Compliant | REACH Unaffected | niedrig |
| CL10C180JB8NNNC | Samsung Electro Mechanics | C1201, C1202 | konform | digikey: ROHS3 Compliant; mouser: RoHS Compliant | REACH Unaffected | niedrig |
| CL10C220JB8NNNC | Samsung Electro Mechanics | C502, C504 | konform | digikey: ROHS3 Compliant; mouser: RoHS Compliant | REACH Unaffected | niedrig |
| CL21A226MAQNNNE | Samsung Electro Mechanics | C1001, C1107, C503, C505, C907, C909 | konform | digikey: ROHS3 Compliant; mouser: RoHS Compliant | REACH Unaffected | niedrig |
| CL21B104KCFNNNE | Samsung Electro Mechanics | C501, C602, C702 | konform | digikey: ROHS3 Compliant; mouser: RoHS Compliant | REACH Unaffected | niedrig |
| CL21B225KAFNNNE | Samsung Electro Mechanics | C605, C705 | konform | digikey: ROHS3 Compliant; mouser: RoHS Compliant | REACH Unaffected | niedrig |
| CL31A106KBHNNNE | Samsung Electro Mechanics | C901, C903 | konform | digikey: ROHS3 Compliant; mouser: RoHS Compliant | REACH Unaffected | niedrig |
| EEEFT1H331AP | PANASONIC | C904 | konform | digikey: ROHS3 Compliant; mouser: RoHS Compliant | REACH Unaffected | niedrig |
| G5LE-14 DC5 | Omron Electronics | K601, K602, K701, K702, K801 | konform | digikey: ROHS3 Compliant; mouser: RoHS Compliant | REACH Unaffected | mittel (Beschichtung, Kunststoff, Flammschutz) |
| G6K-2F-Y-TR DC5 | Omron Electronics | K101, K102, K103, K104, K105, K201, K202, K203, K204, K205, K301, K302, K303, K304, K305, K306, K401, K402, K403, K404, K405, K406, K501, K502, K503, K504, K505, K506 | konform | digikey: ROHS3 Compliant; mouser: RoHS Compliant | REACH Unaffected | mittel (Beschichtung, Kunststoff, Flammschutz) |
| GZ1608D601TF | Sunlord | FB1201, FB501 | konform | digikey: ROHS3 Compliant | REACH Unknown | mittel (Draht, Beschichtung, Verguss) |
| INA240A1PWR | Texas Instruments | U601, U701 | konform | digikey: ROHS3 Compliant; mouser: RoHS Compliant | REACH Unaffected | niedrig |
| LM393DR2G | onsemi | U1004 | konform | digikey: ROHS3 Compliant; mouser: RoHS Compliant | REACH Unaffected | niedrig |
| LTV-817S-TA1-C | Lite On | U603, U703 | konform | digikey: ROHS3 Compliant; mouser: RoHS Compliant | REACH Unknown | niedrig |
| MCP3208T-CI/SL | Microchip Tech | U1003 | konform | digikey: ROHS3 Compliant; mouser: RoHS Compliant | REACH Unaffected | niedrig |
| MMBT3906LT1G | onsemi | Q603, Q703 | konform | digikey: ROHS3 Compliant; mouser: RoHS Compliant | REACH Unaffected | niedrig |
| OPA2365AIDR | Texas Instruments | U501 | konform | digikey: ROHS3 Compliant; mouser: RoHS Compliant | REACH Unaffected | niedrig |
| RF1334-000 | Littelfuse | F501, F502 | konform | mouser: RoHS Compliant | unbekannt | mittel (Draht, Beschichtung, Verguss) |
| S10MC | MDD Microdiode Semiconductor | D603, D604, D703, D704 | konform | digikey: ROHS3 Compliant | REACH Unaffected | niedrig |
| SMAJ5.0A | MDD Microdiode Semiconductor | D903 | konform | digikey: ROHS3 Compliant | REACH Unaffected | niedrig |
| SMBJ28A | MDD Microdiode Semiconductor | D902 | konform | digikey: ROHS3 Compliant | REACH Unaffected | niedrig |
| SN74LVC1G3157DBVR | Texas Instruments | U101, U201, U301, U401, U503 | konform | digikey: ROHS3 Compliant; mouser: RoHS Compliant | REACH Unaffected | niedrig |
| SS34 | MDD Microdiode Semiconductor | D1001, D904 | konform | digikey: ROHS3 Compliant | REACH Unaffected | niedrig |
| SS54 | MDD Microdiode Semiconductor | D901 | konform | digikey: ROHS3 Compliant | REACH Unaffected | niedrig |
| TLV9062IDR | Texas Instruments | U502 | konform | digikey: ROHS3 Compliant; mouser: RoHS Compliant | REACH Unaffected | niedrig |
| TPIC6B595DWR | Texas Instruments | U1101, U1102, U1103, U1104, U1105, U1106 | konform | digikey: ROHS3 Compliant; mouser: RoHS Compliant | REACH Unaffected | niedrig |
| W5500 | WIZNET | U1201 | konform | digikey: ROHS3 Compliant; mouser: RoHS Compliant | REACH Unaffected | niedrig |
| XT30PW-M30.G.Y | Changzhou Amass Elec | J601, J701, J801 | konform | digikey (Basis-MPN XT30PW-M30): ROHS3 Compliant | REACH Unknown | mittel (Beschichtung, Kunststoff, Flammschutz) |
