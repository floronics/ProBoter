"""Netzspezifikation mux-v2: PARTS, NETS, NO_CONNECT. Quelle der Wahrheit fuer Schaltplan und Pruefung."""
from collections import OrderedDict
R6, C6, C8, C12, R12, R8 = "Resistor_SMD:R_0603_1608Metric", "Capacitor_SMD:C_0603_1608Metric", "Capacitor_SMD:C_0805_2012Metric", "Capacitor_SMD:C_1206_3216Metric", "Resistor_SMD:R_1206_3216Metric", "Resistor_SMD:R_0805_2012Metric"
SO8, SO14, SO16 = "Package_SO:SOIC-8_3.9x4.9mm_P1.27mm", "Package_SO:SOIC-14_3.9x8.7mm_P1.27mm", "Package_SO:SOIC-16_3.9x9.9mm_P1.27mm"
FU = "Fuse:Fuse_Littelfuse-NANO2-451_453"; S23 = "Package_TO_SOT_SMD:SOT-23"; TB = "mux:Phoenix_MKDS-1,5-%d-5.08_Kante%.0s"
# key: (Wert, Symbol, Footprint, LCSC, MPN, Basic)
PN = {
 "G6K": ("G6K-2F-Y DC5", "Relay:G6K-2", "Relay_SMD:Relay_DPDT_Omron_G6K-2F-Y", "C47190", "G6K-2F-Y-TR DC5", 0),
 "G5LE": ("G5LE-14 DC5", "Relay:G5LE-1", "mux:Relay_SPDT_Omron-G5LE-1_D1.4", "C116963", "G5LE-14 DC5", 0),
 "HF2150": ("HF2150-1A-5DE", "Relay:Relay_SPST-NO", "mux:Relay_SPST_Hongfa-HF2150-1A", "C87365", "HF2150-1A-5DE", 0),
 "SMA": ("SMA", "Connector:Conn_Coaxial", "Connector_Coaxial:SMA_BAT_Wireless_BWSMA-KWE-Z001", "C496551", "BWSMA-KWE-Z001", 0),
 "XTM": ("XT30PW-M", "Connector_Generic:Conn_01x02", "mux:AMASS_XT30PW-M_Kante", "C431092", "XT30PW-M30.G.Y", 0),
 "XTF": ("XT30UPB-F", "Connector_Generic:Conn_01x02", "mux:AMASS_XT30UPB-F_Schmal", "C108769", "XT30UPB-F30.G.Y", 0),
 "XT60M": ("XT60PW-M", "Connector_Generic:Conn_01x02", "mux:AMASS_XT60PW-M_Kante", "C98732", "XT60PW-M", 0),
 "XT60F": ("XT60PB-F", "Connector_Generic:Conn_01x02", "mux:AMASS_XT60PB-F_Vertical", "C19268038", "XT60PB-F.G.Y", 0),
 "TB2": ("WJ500V-5.08-2P", "Connector:Screw_Terminal_01x02", TB % (2, 2), "C8465", "WJ500V-5.08-2P", 0),
 "TB4": ("WJ500V-5.08-4P", "Connector:Screw_Terminal_01x04", TB % (4, 4), "C42377749", "WJ500V-5.08-04P-14-00A", 0),
 "XH4": ("XH-4A", "Connector_Generic:Conn_01x04", "mux:XH-4A_1x04_P2.50mm_Vertical", "C37815", "XH-4A", 0),
 "SOCL": ("Pico 2 H, Pins 1-20", "mux:PICO2_SOCKET_L", "mux:PinSocket_1x20_Pico", "C7499336", "ZX-PM2.54-1-20PY", 0),
 "SOCR": ("Pico 2 H, Pins 21-40", "mux:PICO2_SOCKET_R", "mux:PinSocket_1x20_Pico", "C7499336", "ZX-PM2.54-1-20PY", 0),
 "BSP149": ("BSP149", "Transistor_FET:BSP129", "Package_TO_SOT_SMD:SOT-223-3_TabPin2", "C534558", "BSP149H6327", 0),
 "AO3400": ("AO3400A", "Transistor_FET:AO3400A", S23, "C20917", "AO3400A", 1),
 "IRFS": ("IRFS7537", "Transistor_FET:Q_NMOS_GDS", "Package_TO_SOT_SMD:TO-263-2", "C538034", "IRFS7537TRLPBF", 0),
 "BAT54S": ("BAT54S", "Diode:BAT54S", S23, "C408389", "BAT54S", 0),
 "BAV99": ("BAV99", "Diode:BAV99", S23, "C2500", "BAV99,215", 1),
 "BAV199": ("BAV199", "Diode:BAV99", S23, "C145516", "BAV199LT1G", 0), "PNP": ("MMBT3906", "Transistor_BJT:MMBT3906", S23, "C53444", "MMBT3906LT1G", 0),
 "1N4148": ("1N4148W", "Device:D", "Diode_SMD:D_SOD-123", "C81598", "1N4148W", 1),
 "ES1JW": ("ES1JW", "Device:D", "Diode_SMD:D_SOD-123F", "C18199137", "ES1JW", 0),
 "S10MC": ("S10MC", "Device:D", "Diode_SMD:D_SMC", "C64933", "S10MC", 0),
 "SS34": ("SS34", "Device:D_Schottky", "Diode_SMD:D_SMA", "C8678", "SS34", 1),
 "SS54": ("SS54", "Device:D_Schottky", "Diode_SMD:D_SMA", "C22452", "SS54", 1),
 "SMCJ33": ("SMCJ33A", "Device:D_Zener", "Diode_SMD:D_SMC", "C438109", "SMCJ33A", 0),
 "SMBJ28": ("SMBJ28A", "Device:D_Zener", "Diode_SMD:D_SMB", "C113997", "SMBJ28A", 0),
 "SMCJ12": ("SMCJ12A", "Device:D_Zener", "Diode_SMD:D_SMC", "C42371539", "SMCJ12A", 0),
 "SMAJ6": ("SMAJ6.0A", "Device:D_Zener", "Diode_SMD:D_SMA", "C364284", "SMAJ6.0A", 0),
 "ESDL": ("PESD5V0F1BL", "Device:D_TVS", "Diode_SMD:D_SOD-882", "C45961", "PESD5V0F1BL,315", 0),
 "Z15": ("BZT52C15", "Device:D_Zener", "Diode_SMD:D_SOD-123", "C173427", "BZT52C15", 0),
 "LED": ("rot", "Device:LED", "LED_SMD:LED_0603_1608Metric", "C2286", "KT-0603R", 1),
 "TPIC": ("TPIC6B595DWR", "mux:TPIC6B595DWR", "Package_SO:SOIC-20W_7.5x12.8mm_P1.27mm", "C7094", "TPIC6B595DWR", 0),
 "INA240": ("INA240A1PWR", "Amplifier_Current:INA240A1PW", "Package_SO:TSSOP-8_4.4x3mm_P0.65mm", "C93965", "INA240A1PWR", 0),
 "3157": ("SN74LVC1G3157", "74xGxx:74LVC1G3157", "Package_TO_SOT_SMD:SOT-23-6", "C10426", "SN74LVC1G3157DBVR", 0),
 "OPA2365": ("OPA2365", "Amplifier_Operational:TLV9062xD", SO8, "C130011", "OPA2365AIDR", 0),
 "TLV9062": ("TLV9062", "Amplifier_Operational:TLV9062xD", SO8, "C398355", "TLV9062IDR", 0),
 "MCP3208": ("MCP3208", "Analog_ADC:MCP3208", SO16, "C626764", "MCP3208T-CI/SL", 0),
 "LM393": ("LM393", "Comparator:LM393", SO8, "C7955", "LM393DR2G", 1),
 "HC74": ("74HC74D", "74xx:74HC74", SO14, "C27597", "74HC74D,653", 0),
 "AHCT125": ("74AHCT125", "74xx:74LS125", SO14, "C842299", "74AHCT125S14-13", 0),
 "LTV817": ("LTV-817S", "Isolator:LTV-817S", "Package_DIP:SMDIP-4_W9.53mm", "C109227", "LTV-817S-TA1-C", 1),
 "B0512": ("B0512S-1WR3", "mux:B0512S-1WR3", "mux:Converter_EVISUN_BxxxxS-1WR3_THT", "C7465188", "B0512S-1WR3", 0),
 "DEXU": ("URB2405YMD-20WR3", "mux:URB2405YMD-20WR3", "mux:Converter_DEXU_URB24xxYMD-20WR3_THT", "C7461411", "URB2405YMD-20WR3", 0),
 "W5500": ("W5500", "Interface_Ethernet:W5500", "Package_QFP:LQFP-48_7x7mm_P0.5mm", "C32843", "W5500", 0),
 "RJ45": ("HR911105A", "Connector:RJ45_Hanrun_HR911105A_Horizontal", "Connector_RJ:RJ45_Hanrun_HR911105A_Horizontal", "C12074", "HR911105A", 0),
 "XTAL": ("25 MHz", "Device:Crystal_GND24", "Crystal:Crystal_SMD_3225-4Pin_3.2x2.5mm", "C9006", "X322525MOB4SI", 1),
 "SW": ("RESET", "Switch:SW_Push", "Button_Switch_SMD:SW_Push_1P1T_XKB_TS-1187A", "C318884", "TS-1187A-B-A-B", 1),
 "F6A3": ("6,3 A T", "Device:Fuse", FU, "C182978", "24E1630A", 0), "F2A5": ("2,5 A T", "Device:Fuse", FU, "C178986", "045202.5MRL", 0),
 "F8A": ("8 A T", "Device:Fuse", FU, "C136390", "JFC2410-1800TS", 0), "F2A": ("2 A T", "Device:Fuse", FU, "C136382", "JFC2410-1200TS", 0),
 "PTCG": ("PTC 0,14 A 60 V", "Device:Polyfuse", "Fuse:Fuse_1812_4532Metric", "C207187", "RF1334-000", 0),
 "PTCH": ("PTC 0,5 A 30 V", "Device:Polyfuse", "Fuse:Fuse_1206_3216Metric", "C720075", "JK-nSMD050-30", 0),
 "L10U": ("10 uH", "Device:L", "Inductor_SMD:L_Changjiang_FXL0630", "C167223", "FXL0630-100-M", 0),
 "FB": ("600R@100MHz", "Device:FerriteBead", "Inductor_SMD:L_0603_1608Metric", "C1002", "GZ1608D601TF", 1),
 "RSH": ("10m 1% 3W", "Device:R", "Resistor_SMD:R_2512_6332Metric", "C46961753", "RE2512F3R010", 0),
 "R10P": ("10R 0,1%", "Device:R", R12, "C309661", "RT1206BRD0710RL", 0),
 "R2K4P": ("2,4k 1206", "Device:R", R12, "C17949", "1206W4F2401T5E", 0),
 "R22K12": ("22k 1206", "Device:R", R12, "C114942", "RC1206FR-0722KL", 0),
 "R1K2P": ("1,2k 1210", "Device:R", "Resistor_SMD:R_1210_3225Metric", "C474217", "1210W2F1201T5E", 0), "C2U225": ("2u2/25V", "Device:C", C8, "C19110", "CL21B225KAFNNNE", 0),
 "C330U": ("330u/50V", "Device:C_Polarized", "Capacitor_SMD:CP_Elec_10x10.5", "C178596", "EEEFT1H331AP", 0), "F12A": ("12 A T", "Device:Fuse", FU, "C151123", "0452012.MRL", 0),
 "R12K4": ("12,4k 1%", "Device:R", R6, "C22865", "0603WAF1242T5E", 0),
 "C1000U": ("1000u/50V", "Device:C_Polarized", "Capacitor_THT:CP_Radial_D13.0mm_P5.00mm", "C47344169", "ERG50V1000M13X25", 0),
 "C100U": ("100u/50V", "Device:C_Polarized", "Capacitor_SMD:CP_Elec_6.3x7.7", "C47023117", "RVT50V100M6X8", 0),
 "C470U": ("470u/10V", "Device:C_Polarized", "Capacitor_SMD:CP_Elec_6.3x7.7", "C335982", "RVT1A471M0607", 0),
 "C2N2Y": ("2n2/2kV", "Device:C", C12, "C41018", "1206B222K202NT", 0), "C1NY": ("1n/2kV", "Device:C", C12, "C9196", "1206B102K202NT", 1),
 "C100N100": ("100n/100V", "Device:C", C8, "C28233", "CL21B104KCFNNNE", 1), "C10U50": ("10u/50V", "Device:C", C12, "C13585", "CL31A106KBHNNNE", 1),
 "C22U": ("22u/25V", "Device:C", C8, "C45783", "CL21A226MAQNNNE", 1),
 "TP": ("TP", "Connector:TestPoint", "TestPoint:TestPoint_Pad_D1.5mm", "", "", 0),
 "SJ": ("offen", "Jumper:SolderJumper_2_Open", "Jumper:SolderJumper-2_P1.3mm_Open_RoundedPad1.0x1.5mm", "", "", 0),
 "MH": ("M3", "Mechanical:MountingHole_Pad", "MountingHole:MountingHole_3.2mm_M3_Pad_Via", "", "", 0),
}
for v, l, m in [("33R", "C23140", "0603WAF330JT5E"), ("49R9", "C23185", "0603WAF499JT5E"), ("100R", "C22775", "0603WAF1000T5E"), ("120R", "C22787", "0603WAF1200T5E"), ("200R", "C8218", "0603WAF2000T5E"), ("300R", "C23025", "0603WAF3000T5E"), ("330R", "C23138", "0603WAF3300T5E"),
                ("680R", "C23228", "0603WAF6800T5E"), ("1k", "C21190", "0603WAF1001T5E"), ("2k2", "C4190", "0603WAF2201T5E"), ("2k7", "C13167", "0603WAF2701T5E"), ("3k3", "C22978", "0603WAF3301T5E"), ("4k7", "C23162", "0603WAF4701T5E"), ("5k6", "C23189", "0603WAF5601T5E"), ("10k", "C25804", "0603WAF1002T5E"),
                ("12k", "C22790", "0603WAF1202T5E"), ("15k", "C22809", "0603WAF1502T5E"), ("18k", "C25810", "0603WAF1802T5E"), ("22k", "C31850", "0603WAF2202T5E"), ("100k", "C25803", "0603WAF1003T5E"), ("1M", "C22935", "0603WAF1004T5E"), ("10R", "C22859", "0603WAF100JT5E")]:
    PN[v] = (v, "Device:R", R6, l, m, 1)
for v, l, m in [("18p", "C1647", "CL10C180JB8NNNC"), ("22p", "C1653", "CL10C220JB8NNNC"), ("1n", "C1588", "CL10B102KB8NNNC"), ("6n8", "C1631", "0603B682K500NT"), ("10n", "C57112", "0603B103K500NT"), ("22n", "C21122", "CL10B223KB8NNNC"), ("100n", "C14663", "CC0603KRX7R9BB104"),
                ("1u", "C15849", "CL10A105KB8NNNC"), ("2u2", "C23630", "CL10A225KO8NNNC"), ("4u7", "C19666", "CL10A475KO8NNNC"), ("10u", "C96446", "CL10A106MA8NRNC")]:
    PN[v] = (v, "Device:C", C6, l, m, 1)

PARTS, NETS, NO_CONNECT = OrderedDict(), OrderedDict(), []
def P(refs, key, value=None, **props):
    for ref in refs.split():
        v, sym, fp, lcsc, mpn, basic = PN[key]
        assert ref not in PARTS, ref
        pr = {"Footprint": fp}
        if lcsc: pr.update({"LCSC": lcsc, "MPN": mpn, "JLC": "Basic" if basic else "Extended"})
        pr.update(props); PARTS[ref] = (sym, value or v, fp, pr)
def N(name, pins):
    for x in pins.split():
        r, p = x.rsplit(".", 1); NETS.setdefault(name, []).append((r, p))
def X(pins):
    for x in pins.split(): NO_CONNECT.append(tuple(x.rsplit(".", 1)))

# ---------------------------------------------------------------- Pruefspitzen 1 bis 4
for n in range(1, 5):
    b = lambda k: f"{n}{k:02d}"
    P(f"J{b(1)}", "SMA", f"PROBE {n}"); P(f"J{b(2)}", "SMA", f"SCOPE CH{n}"); P(f"J{b(3)}", "XH4", f"HEAD {n}")
    for k, f in ((1, "K1"), (2, "K2"), (3, "K3"), (4, "K4"), (5, "K5")): P(f"K{b(k)}", "G6K", Funktion=f"P{n}-{f}")
    if n > 2: P(f"K{b(6)}", "G6K", Funktion="K_SHI" if n == 3 else "K_SLO")
    P(f"Q{b(1)} Q{b(2)}", "BSP149"); P(f"D{b(1)}", "BAT54S"); P(f"D{b(2)}", "BAV199"); P(f"U{b(1)}", "3157")
    P(f"R{b(1)}", "49R9"); P(f"R{b(2)}", "120R"); P(f"R{b(4)} R{b(5)}", "100R"); P(f"R{b(3)}", "R22K12"); P(f"R{b(6)}", "4k7"); P(f"R{b(7)}", "1k"); P(f"R{b(8)}", "10k")
    P(f"C{b(1)} C{b(3)}", "100n"); P(f"C{b(2)}", "10n"); P(f"TP{b(1)}", "TP")
    J = f"P{n}_"; K = lambda k: f"K{b(k)}"
    N(f"PROBE{n}", f"J{b(1)}.1 {K(1)}.3")
    N(J + "A", f"{K(1)}.2 {K(2)}.3 {K(2)}.6"); N(J + "B", f"{K(2)}.2 {K(2)}.7 {K(4)}.3"); N(J + "C", f"{K(4)}.2 {K(5)}.3")
    N(J + "D", f"{K(2)}.4 {K(2)}.5")
    if n < 3: N(J + "D", f"{K(3)}.3 {K(3)}.6")
    else:
        N(J + "D", f"{K(6)}.3 {K(6)}.6"); N(J + "E", f"{K(6)}.2 {K(6)}.7 {K(3)}.3 {K(3)}.6"); N("SENSE_HI" if n == 3 else "SENSE_LO", f"{K(6)}.4 {K(6)}.5")
    N("DMM_HI_P", f"{K(3)}.2 {K(3)}.7"); N("DMM_LO_P", f"{K(3)}.4 {K(3)}.5"); N("GEN_BUS", f"{K(4)}.4"); N(f"DIG{n}", f"{K(5)}.4 Q{b(1)}.2 R{b(3)}.1")
    N(f"SC{n}_K", f"{K(1)}.4 {K(1)}.6"); N(f"SC{n}_T", f"{K(1)}.7 R{b(1)}.1"); N("GND", f"R{b(1)}.2 J{b(1)}.2 J{b(2)}.2")
    N(f"SC{n}_K" if n == 2 else f"SC{n}", f"J{b(2)}.1")
    X(f"{K(1)}.5 {K(4)}.5 {K(4)}.6 {K(4)}.7 {K(5)}.2 {K(5)}.5 {K(5)}.6 {K(5)}.7")
    N(f"DIG{n}_S1", f"Q{b(1)}.3 R{b(2)}.1 R{b(5)}.1"); N(f"DIG{n}_S2", f"Q{b(2)}.3 R{b(2)}.2 R{b(4)}.1")
    N(f"DIG{n}_G1", f"Q{b(1)}.1 R{b(4)}.2"); N(f"DIG{n}_G2", f"Q{b(2)}.1 R{b(5)}.2")
    N(f"DIG{n}_L", f"Q{b(2)}.2 D{b(1)}.3 U{b(1)}.4"); N("GND", f"D{b(1)}.1 U{b(1)}.2 U{b(1)}.3 R{b(6)}.2 C{b(1)}.2 D{b(2)}.1 C{b(2)}.2 C{b(3)}.2 J{b(3)}.4")
    N("+3V3", f"D{b(1)}.2 U{b(1)}.5 C{b(1)}.1 D{b(2)}.2"); N("VTEST", f"U{b(1)}.1"); N(f"DIG{n}_SEL", f"U{b(1)}.6 R{b(6)}.1")
    N(f"DIG{n}_F", f"R{b(3)}.2 D{b(2)}.3 R{b(7)}.1"); N(f"DIG{n}_ADC", f"R{b(7)}.2 C{b(2)}.1 TP{b(1)}.1")
    N("+5V_HEAD", f"J{b(3)}.1"); N(f"HEAD{n}_SW", f"J{b(3)}.2"); N(f"HEAD{n}_RSV", f"J{b(3)}.3 R{b(8)}.1"); N(f"HEAD{n}_ADC", f"R{b(8)}.2 C{b(3)}.1")
    for k in range(1, 7 if n > 2 else 6): N("VCOIL", f"{K(k)}.1"); N(f"DRV_{K(k)}", f"{K(k)}.8")

# ---------------------------------------------------------------- Messgeraete
P("J501", "TB4", "DMM"); P("J502", "TB2", "DUT-GND"); P("J503", "SMA", "GEN IN")
for r, f in (("K501", "K_PRE"), ("K502", "K_ISCA"), ("K503", "K_ISCB"), ("K504", "K_DMMSRC"), ("K505", "K_IQSEL"), ("K506", "K_LOGND")):
    P(r, "G6K", Funktion=f); N("VCOIL", r + ".1"); N("DRV_" + r, r + ".8")
N("SC1_K", "K501.3"); N("PRE_BYP", "K501.2 K501.7"); N("PRE_IN", "K501.4"); N("SC1", "K501.6"); N("PRE_OUT", "K501.5")
N("SC4", "K502.3"); N("SC4_K", "K502.2"); N("ISENSE_A", "K502.4"); X("K502.5 K502.6 K502.7")
N("SC3", "K503.3"); N("SC3_K", "K503.2"); N("ISENSE_B", "K503.4"); X("K503.5 K503.6 K503.7")
N("DMM_HI", "J501.1 K504.3"); N("DMM_LO", "J501.2 K504.6"); N("SENSE_HI", "J501.3"); N("SENSE_LO", "J501.4")
N("DMM_HI_P", "K504.2"); N("DMM_LO_P", "K504.7 K506.3 K506.6"); N("IQ_HI", "K504.4 K505.3"); N("IQ_LO", "K504.5 K505.6")
N("IQA_HI", "K505.2"); N("IQB_HI", "K505.4"); N("IQA_LO", "K505.7"); N("IQB_LO", "K505.5"); N("LOGND", "K506.4 K506.5 F502.1"); N("GND", "F502.2 J502.1 J502.2"); X("K506.2 K506.7")
# Generator
P("F501", "PTCG"); P("D501 D502 D503 D504", "ES1JW"); P("D505", "SMCJ12"); P("F502", "PTCG")
N("GEN_BUS", "F501.1"); N("GEN_IN", "F501.2 J503.1 D501.2 D502.1"); N("GEN_CP", "D501.1 D503.1 D505.1"); N("GEN_CN", "D502.2 D504.2 D505.2"); N("GND", "D503.2 D504.1 J503.2")
# Vorverstaerker
P("U501", "OPA2365"); P("D506", "BAV99"); P("C501", "C100N100"); P("R501", "1k"); P("R502 R508", "100k"); P("R503 R505", "2k7"); P("R504 R506", "300R"); P("C502 C504", "22p"); P("C503 C505", "C22U")
P("C506", "1u"); P("R507", "49R9"); P("R509 R510", "10k"); P("C507 C509", "10u"); P("C508 C510", "100n"); P("FB501", "FB"); P("TP502 TP503", "TP")
N("PRE_IN", "C501.1"); N("PRE_1", "C501.2 R501.1"); N("PRE_A", "R501.2 D506.3 R502.1 U501.3"); N("PRE_VM", "R502.2 R509.2 R510.1 C507.1 C508.1 TP502.1"); N("PRE_F1", "U501.2 R503.1 C502.1 R504.1"); N("PRE_G1", "R504.2 C503.1")
N("PRE_O1", "U501.1 R503.2 C502.2 U501.5 TP503.1"); N("PRE_F2", "U501.6 R505.1 C504.1 R506.1"); N("PRE_G2", "R506.2 C505.1"); N("PRE_O2", "U501.7 R505.2 C504.2 C506.1"); N("PRE_O3", "C506.2 R508.1 R507.1"); N("PRE_OUT", "R507.2")
N("+5V", "FB501.1"); N("+5VA", "FB501.2 C509.1 C510.1 U501.8 R509.1 D506.2"); N("GND", "C503.2 C505.2 R508.2 R510.2 C507.2 C508.2 C509.2 C510.2 U501.4 D506.1")
# VTEST und Referenz
P("U502", "TLV9062"); P("U503", "3157"); P("R511", "12k"); P("R512 R513", "1k"); P("R514", "4k7"); P("R515", "10R"); P("C511 C512 C513 C515", "100n"); P("C514", "10u"); P("TP501 TP504 TP505", "TP")
N("+3V3", "R515.1 R513.1 U503.5 C512.1"); N("+3V3A", "R515.2 C514.1 C515.1 R511.1 TP504.1"); N("VT_REF", "R511.2 R512.1 C511.1 U502.3 U502.5"); N("VT_BUF", "U502.1 U502.2 U503.3"); N("VT_NC", "U502.6 U502.7"); N("VT_3V3", "R513.2 U503.1")
N("VTEST", "U503.4 TP501.1"); N("VTEST_SEL", "U503.6 R514.1"); N("+5V", "U502.8 C513.1"); N("GND", "R512.2 C511.2 U502.4 C513.2 C514.2 C515.2 U503.2 C512.2 R514.2 TP505.1")

# ---------------------------------------------------------------- Leistungspfade A und B
for h, A, fuse, vin in ((6, "A", "F6A3", "8 V / 5 A"), (7, "B", "F2A5", "30 V / 2 A")):
    r = lambda s: " ".join(x[:2] + str(h) + x[2:] if x[1] == "P" else x[0] + str(h) + x[1:] for x in s.split())
    p = f"P{A}_"
    def n(name, pins): N(name, r(pins))
    P(r("J01"), "XTM", f"PSU-{A} IN {vin}"); P(r("J02"), "TB2", "ZUSATZ-C"); P(r("J03"), "XTF", f"DUT {A} OUT"); P(r("F01"), fuse); P(r("D01 D02"), "SMCJ33"); P(r("C01"), "C1000U"); P(r("C02"), "C100N100"); P(r("R01 R02"), "R2K4P")
    P(r("K01"), "G5LE", Funktion=f"K_PSU{A}"); P(r("K02"), "G5LE", Funktion=f"K_BYP{A}"); P(r("Q01"), "IRFS"); P(r("Q02"), "AO3400"); P(r("Q03"), "PNP"); P(r("R03"), "RSH"); P(r("U01"), "INA240"); P(r("R04"), "49R9"); P(r("C03"), "100n")
    P(r("R05 R06 R07 R08"), "R10P"); P(r("D03 D04"), "S10MC"); P(r("R09 R10"), "1k")
    P(r("U02"), "B0512"); P(r("C04"), "4u7"); P(r("C05"), "C2U225"); P(r("R11"), "R1K2P"); P(r("D05 D06 D12"), "Z15"); P(r("U03"), "LTV817"); P(r("R12"), "680R"); P(r("R13"), "10k"); P(r("R14"), "18k"); P(r("R15"), "5k6"); P(r("R16"), "2k2"); P(r("JP01 JP02"), "SJ")
    P(r("D07 D08"), "LED"); P(r("D09 D10 D11 D13"), "1N4148"); P(r("R17 R18"), "1k"); P(r("R19"), "100k"); P(r("TP01 TP02 TP03 TP04 TP05 TP06"), "TP")
    n(p + "IN", "J01.2 F01.1"); n(p + "F", "F01.2 D01.1 C01.1 C02.1 R01.1 J02.1 K01.1"); n(p + "DIS", "R01.2 R02.1"); n("PGND", "J01.1 D01.2 C01.2 C02.2 R02.2 J02.2 D02.2 J03.1 TP05.1")
    n(p + "SW", "K01.3 Q01.2"); X(r("K01.4")); n(p + "G", "Q01.1 R14.2 R15.2 R16.2 D06.1 TP02.1 D11.2"); n(p + "GE", "D11.1 Q03.2"); n(p + "S", "Q01.3 D02.1 R03.1 U01.2 U02.3 C05.2 R11.2 D05.2 R13.2 D06.2 TP01.1 Q03.3")
    n(p + "M", "R03.2 U01.3 R05.1 R07.1 D03.2 D04.1 K02.1 R09.1 TP06.1"); n(p + "R1", "R05.2 R06.1"); n(p + "R2", "R07.2 R08.1"); n(p + "OUT", "R06.2 R08.2 D03.1 D04.2 K02.4 R10.1 J03.2"); X(r("K02.3"))
    n(f"IQ{A}_HI", "R09.2"); n(f"IQ{A}_LO", "R10.2")
    n("+5V", "U01.5 C03.1"); n("GND", "U01.1 U01.4 U01.6 U01.7 C03.2 U02.1 C04.2 R19.2"); n(f"IS{A}_RAW", "U01.8 R04.1 TP04.1"); n(f"ISENSE_{A}", "R04.2")
    n("VCOIL", "K01.2 K02.2 U02.2 C04.1 R12.1 R17.1 R18.1 D12.2"); n(p + "BKZ", "D10.1 D12.1"); n(p + "12V", "U02.4 C05.1 R11.1 D05.1 U03.4 TP03.1"); n(p + "LED", "R12.2 U03.1"); n(f"DRV_SW{A}", "U03.2")
    n(p + "D", "U03.3 R13.1 R14.1 JP01.1 JP02.1 Q03.1"); n(p + "J1", "JP01.2 R15.1"); n(p + "J2", "JP02.2 R16.1")
    n(f"DRV_{r('K01')}", "K01.5 D09.1"); n(p + "L1", "R17.2 D07.2"); n(p + "L2", "D07.1 D09.2"); n(p + "BK", "K02.5 Q02.3 D10.2 D13.1"); n(p + "L4", "D08.1 D13.2"); n(p + "L3", "R18.2 D08.2"); n(f"DRV_{r('K02')}", "Q02.2"); n(f"BYP_EN_{A}", "Q02.1 R19.1")

# ---------------------------------------------------------------- Lastpfad und Massebruecke
P("J801", "XT60M", "DUT OUT 30 V / 8 A"); P("J802", "XT60F", "LAST"); P("F801", "F12A"); P("D801", "SMCJ33"); P("K801", "HF2150", Funktion="K_LOAD"); P("D802", "LED"); P("D803", "1N4148"); P("R801", "1k"); P("R802", "10k"); P("JP801", "SJ"); P("TP801 TP802", "TP")
N("LD_IN", "J801.2 F801.1"); N("LD_F", "F801.2 D801.1 K801.14 TP801.1"); N("LD_OUT", "K801.13 J802.2"); N("PGND", "J801.1 J802.1 D801.2 R802.1 JP801.1 TP802.1"); N("GND", "R802.2 JP801.2")
N("VCOIL", "K801.A1 R801.1"); N("DRV_K801", "K801.A2 D803.1"); N("LD_L1", "R801.2 D802.2"); N("LD_L2", "D802.1 D803.2")

# ---------------------------------------------------------------- Versorgung
P("J901", "TB2", "24 V IN"); P("J902", "TB2", "NOT-HALT (Oeffner)"); P("F901", "F2A"); P("F902", "PTCH"); P("D901", "SS54"); P("D902", "SMBJ28"); P("C901 C903", "C10U50"); P("L901", "L10U"); P("C902", "C100U"); P("C904", "C330U"); P("U901", "DEXU"); P("C905", "C2N2Y")
P("C906", "C470U"); P("C907 C909", "C22U"); P("C908 C910", "100n"); P("D903", "SMAJ6"); P("D904", "SS34"); P("D905", "LED"); P("R901", "1k"); P("R902", "3k3"); P("R903", "4k7"); P("C911", "100n"); P("TP901 TP902 TP903 TP904 TP905", "TP")
N("+24V_IN", "J901.1 F901.1"); N("V24_FU", "F901.2 D901.2"); N("V24_D", "D901.1 D902.1 C901.1 C902.1 L901.1"); N("+24V_F", "L901.2 C903.1 C904.1 U901.1 TP901.1"); N("GND24", "J901.2 D902.2 C901.2 C902.2 C903.2 C904.2 U901.2 C905.1 TP905.1")
X("U901.3 U901.5"); N("+5V", "U901.6 C906.1 C907.1 C908.1 D903.1 R901.1 J902.1 F902.1 TP902.1"); N("GND", "U901.4 C905.2 C906.2 C907.2 C908.2 D903.2 D905.1 D904.2 C909.2 C910.2 R903.2 C911.2 TP904.1")
N("PWR_LED", "R901.2 D905.2"); N("VCOIL", "J902.2 D904.1 C909.1 C910.1 R902.1 TP903.1"); N("VCOIL_OK", "R902.2 R903.1 C911.1"); N("+5V_HEAD", "F902.2")

# ---------------------------------------------------------------- Steuerung
P("J1001", "SOCL"); P("J1002", "SOCR"); P("D1001", "SS34"); P("C1001", "C22U"); P("C1002 C1003 C1004 C1005 C1006", "100n"); P("SW1001", "SW"); P("D1002", "LED"); P("R1001", "1k")
P("U1002", "AHCT125"); P("U1003", "MCP3208"); P("U1004", "LM393"); P("U1005", "HC74"); P("Q1001", "AO3400"); P("R1002 R1003 R1004 R1005 R1019", "4k7"); P("R1006 R1007 R1008", "33R"); P("R1009", "10k"); P("R1010", "10k"); P("R1011", "18k")
P("R1012", "10k"); P("R1013", "200R"); P("C1007", "100n"); P("R1014 R1015", "1k"); P("C1008 C1009", "10n"); P("R1016 R1017", "10k"); P("C1010 C1011", "1u"); P("U1006", "HC74"); P("Q1002", "AO3400"); P("C1012", "100n"); P("TP1010", "TP"); P("TP1001 TP1002 TP1003 TP1004 TP1005 TP1006 TP1007 TP1008 TP1009", "TP")
G = dict(zip(["GP0", "GP1", "", "GP2", "GP3", "GP4", "GP5", "", "GP6", "GP7", "GP8", "GP9", "", "GP10", "GP11", "GP12", "GP13", "", "GP14", "GP15"], [f"J1001.{i}" for i in range(1, 21)]))
G.update(zip(["GP16", "GP17", "", "GP18", "GP19", "GP20", "GP21", "", "GP22", "RUN", "GP26", "GP27", "", "GP28"], [f"J1002.{i}" for i in range(1, 15)]))
for g, s in dict(GP0="LED_ST", GP2="SER", GP3="SRCK", GP4="RCK", GP5="OUT_EN", GP6="SER_RB", GP7="DIG1_SEL", GP8="DIG2_SEL", GP9="DIG3_SEL", GP14="DIG4_SEL", GP10="ADC_SCK", GP11="ADC_MOSI", GP12="ADC_MISO", GP13="ADC_CS_N", GP15="VTEST_SEL",
                 GP16="LAN_MISO", GP17="LAN_CS_N", GP18="LAN_SCK", GP19="LAN_MOSI", GP20="LAN_RST_N", GP21="LAN_INT_N", GP22="VCOIL_OK", RUN="RUN", GP26="BYP_RD_A", GP27="BYP_RD_B", GP28="BYP_RST").items(): N(s, G[g])
X(G["GP1"] + " J1002.15 J1002.17 J1002.20"); N("GND", "J1001.3 J1001.8 J1001.13 J1001.18 J1002.3 J1002.8 J1002.13 J1002.18"); N("+3V3", "J1002.16 C1002.1 TP1001.1"); N("VSYS", "J1002.19 D1001.1 C1001.1"); N("+5V", "D1001.2"); N("GND", "C1001.2 C1002.2 SW1001.2 TP1009.1")
N("RUN", "SW1001.1"); N("LED_ST", "R1001.1"); N("LED_STA", "R1001.2 D1002.2"); N("GND", "D1002.1")
N("SER", "U1002.2 R1002.1"); N("SRCK", "U1002.5 R1003.1"); N("RCK", "U1002.9 R1004.1"); N("SER_B", "U1002.3 R1006.1"); N("SRCK_B", "U1002.6 R1007.1"); N("RCK_B", "U1002.8 R1008.1"); N("SER5", "R1006.2 TP1003.1"); N("SRCK5", "R1007.2 TP1004.1"); N("RCK5", "R1008.2 TP1005.1")
N("GND", "R1002.2 R1003.2 R1004.2 R1005.2 R1019.2 U1002.1 U1002.4 U1002.10 U1002.12 U1002.13 U1002.7 C1003.2 Q1002.2"); X("U1002.11"); N("+5V", "U1002.14 C1003.1 R1009.1"); N("OUT_EN", "Q1001.1 R1005.1 U1006.3"); N("G_N", "Q1001.3 R1009.2 TP1002.1"); N("G_MID", "Q1001.2 Q1002.3"); N("COIL_LATCH", "Q1002.1 U1006.5 TP1010.1")
N("VCOIL_OK", "U1006.1"); N("+3V3", "U1006.2 U1006.4 U1006.14 U1006.10 U1006.13 C1012.1"); N("GND", "U1006.7 U1006.11 U1006.12 C1012.2"); X("U1006.6 U1006.8 U1006.9")
N("SER_OUT", "R1010.1"); N("SER_RB", "R1010.2 R1011.1"); N("GND", "R1011.2")
for i in range(4): N(f"DIG{i+1}_ADC", f"U1003.{i+1}"); N(f"HEAD{i+1}_ADC", f"U1003.{i+5}")
N("+3V3A", "U1003.15 U1003.16 C1004.1"); N("GND", "U1003.9 U1003.14 C1004.2"); P("R1020", "10k"); P("TP1011 TP1012 TP506", "TP"); N("+3V3A", "R1020.1"); N("+5VA", "TP506.1"); N("OC_A_N", "TP1011.1"); N("OC_B_N", "TP1012.1"); N("ADC_CS_N", "U1003.10 R1020.2"); N("ADC_MOSI", "U1003.11"); N("ADC_MISO", "U1003.12"); N("ADC_SCK", "U1003.13")
N("+5V", "R1012.1 U1004.8 C1005.1"); N("OC_REF", "R1012.2 R1013.1 C1007.1 U1004.3 U1004.5 TP1006.1"); N("GND", "R1013.2 C1007.2 U1004.4 C1005.2 C1008.2 C1009.2")
N("ISA_RAW", "R1014.1"); N("ISB_RAW", "R1015.1"); N("OC_INA", "R1014.2 C1008.1 U1004.2"); N("OC_INB", "R1015.2 C1009.1 U1004.6"); N("OC_A_N", "U1004.1 R1016.2 U1005.1 C1010.1"); N("OC_B_N", "U1004.7 R1017.2 U1005.13 C1011.1")
N("+3V3", "R1016.1 R1017.1 U1005.14 C1006.1 U1005.2 U1005.12 U1005.4 U1005.10"); N("GND", "U1005.7 C1006.2 C1010.2 C1011.2"); N("BYP_RST", "U1005.3 U1005.11 R1019.1")
N("BYP_EN_A", "U1005.5 TP1007.1 R1021.1"); N("BYP_EN_B", "U1005.9 TP1008.1 R1022.1"); P("R1021 R1022", "10k"); N("BYP_RD_A", "R1021.2"); N("BYP_RD_B", "R1022.2"); X("U1005.6 U1005.8")

# ---------------------------------------------------------------- Treiber
P("U1101 U1102 U1103 U1104 U1105 U1106", "TPIC"); P("C1101 C1102 C1103 C1104 C1105 C1106", "100n"); P("C1107", "C22U")
OUT = {1101: ["K101", "K102", "K103", "K104", "K105", "K501", "HEAD1_SW", None], 1102: ["K201", "K202", "K203", "K204", "K205", "K504", "K505", "HEAD2_SW"], 1103: ["K301", "K302", "K303", "K304", "K305", "K306", "K503", "HEAD3_SW"],
       1104: ["K401", "K402", "K403", "K404", "K405", "K406", "K502", "HEAD4_SW"], 1105: ["K601", "K601", "K602", "K602", "K701", "K701", "K702", "K702"], 1106: ["K801", "K801", "K801", "SWA", "SWB", "K506", "K801", "K801"]}
DR = [4, 5, 6, 7, 14, 15, 16, 17]
for i, (u, o) in enumerate(OUT.items()):
    for k, f in enumerate(o):
        if f is None: X(f"U{u}.{DR[k]}")
        else: N(f if f.startswith("HEAD") else "DRV_" + f, f"U{u}.{DR[k]}")
    N("SRCK5", f"U{u}.13"); N("RCK5", f"U{u}.12"); N("G_N", f"U{u}.9"); N("+5V", f"U{u}.2 U{u}.8 C{u}.1"); N("GND", f"U{u}.10 U{u}.11 U{u}.19 C{u}.2"); X(f"U{u}.1 U{u}.20")
    N("SER5" if i == 0 else f"SER_{i}", f"U{u}.3"); N("SER_OUT" if i == 5 else f"SER_{i+1}", f"U{u}.18")
N("+5V", "C1107.1"); N("GND", "C1107.2")

# ---------------------------------------------------------------- LAN
P("U1201", "W5500"); P("J1201", "RJ45", "LAN"); P("Y1201", "XTAL"); P("C1201 C1202", "18p"); P("R1201", "1M"); P("R1202", "R12K4"); P("C1203", "4u7"); P("C1204 C1212", "10n"); P("C1205 C1206 C1207 C1208 C1209", "100n"); P("C1210", "10u"); P("C1211", "22n"); P("C1213 C1214", "6n8"); P("D1201 D1202 D1203 D1204", "ESDL"); N("LAN_TX_P", "D1201.2"); N("LAN_TX_N", "D1202.1"); N("LAN_RX_P", "D1203.1"); N("LAN_RX_N", "D1204.1"); N("GND", "D1201.1 D1202.2 D1203.2 D1204.2")
P("R1203 R1204 R1205 R1206", "49R9"); P("R1207", "10R"); P("R1208 R1209", "330R"); P("C1215", "C1NY"); P("FB1201", "FB"); P("C1216", "100n"); P("C1217", "10u"); P("R1210", "10k"); P("TP1201 TP1202", "TP")
N("+3V3", "FB1201.1 U1201.28 C1216.1 C1217.1 J1201.9 J1201.12 R1210.1"); N("+3V3_LAN", "FB1201.2 " + " ".join(f"U1201.{i}" for i in (4, 8, 11, 15, 17, 21)) + " C1205.1 C1206.1 C1207.1 C1208.1 C1209.1 C1210.1 R1203.1 R1204.1 R1207.1 TP1201.1")
N("GND", " ".join(f"U1201.{i}" for i in (3, 9, 14, 16, 19, 48, 29, 23)) + " C1201.2 C1202.2 Y1201.2 Y1201.4 R1202.2 C1203.2 C1204.2 C1205.2 C1206.2 C1207.2 C1208.2 C1209.2 C1210.2 C1211.2 C1212.2 C1215.1 C1216.2 C1217.2")
X(" ".join(f"U1201.{i}" for i in (7, 12, 13, 18, 24, 26, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47)) + " J1201.7")
N("LAN_XI", "U1201.30 Y1201.1 C1201.1 R1201.1"); N("LAN_XO", "U1201.31 Y1201.3 C1202.1 R1201.2"); N("LAN_EXRES", "U1201.10 R1202.1"); N("LAN_TOCAP", "U1201.20 C1203.1"); N("LAN_1V2", "U1201.22 C1204.1 TP1202.1")
N("LAN_TX_N", "U1201.1 R1203.2 J1201.2"); N("LAN_TX_P", "U1201.2 R1204.2 J1201.1"); N("LAN_TCT", "R1207.2 C1211.1 J1201.4"); N("LAN_RXC_N", "U1201.5 R1205.1 C1213.1"); N("LAN_RXC_P", "U1201.6 R1206.1 C1214.1"); N("LAN_RCT", "R1205.2 R1206.2 C1212.1 J1201.5"); N("LAN_RX_N", "C1213.2 J1201.6"); N("LAN_RX_P", "C1214.2 J1201.3")
N("LAN_LINK_N", "U1201.25 R1208.1"); N("LAN_ACT_N", "U1201.27 R1209.1"); N("LAN_LK", "R1208.2 J1201.10"); N("LAN_AC", "R1209.2 J1201.11"); N("SHIELD_LAN", "J1201.8 J1201.SH C1215.2")
N("LAN_CS_N", "U1201.32"); N("LAN_SCK", "U1201.33"); N("LAN_MISO", "U1201.34"); N("LAN_MOSI", "U1201.35"); N("LAN_INT_N", "U1201.36 R1210.2"); N("LAN_RST_N", "U1201.37")
# ---------------------------------------------------------------- Mechanik
P("H1 H2 H3 H4", "MH"); N("GND", "H1.1 H2.1 H3.1 H4.1")

POWER = {"GND", "PGND", "GND24", "SHIELD_LAN", "+5V", "+3V3", "+3V3A", "+5VA", "VCOIL", "+5V_HEAD", "+3V3_LAN", "+24V_IN", "+24V_F"}
def sheet_of(ref):
    if ref[0] == "H": return "supply"
    num = int("".join(c for c in ref if c.isdigit())); h = num // 100
    return {1: "probe1", 2: "probe2", 3: "probe3", 4: "probe4", 5: "instr", 6: "powerA", 7: "powerB", 8: "load", 9: "supply", 10: "control", 11: "driver", 12: "lan"}[h]
def shared():
    """Netze, die mehr als ein Blatt beruehren und kein Versorgungsnetz sind: {netz: {blaetter}}"""
    o = OrderedDict()
    for n, pins in NETS.items():
        s = OrderedDict.fromkeys(sheet_of(r) for r, _ in pins)
        if len(s) > 1 and n not in POWER: o[n] = list(s)
    return o
if __name__ == "__main__":
    from schlib import lint_spec
    seen = {}
    for n, ps in NETS.items():
        for p in ps:
            assert p[0] in PARTS, (n, p); assert p not in seen, (p, n, seen.get(p)); seen[p] = n
    for p in NO_CONNECT: assert p not in seen, p
    import os
    print(len(PARTS), "Bauteile", len(NETS), "Netze", len(shared()), "blattuebergreifend", len({v[3].get("LCSC") for v in PARTS.values()}), "Positionen")
    lint_spec({r: (s, v, f, p) for r, (s, v, f, p) in PARTS.items()}, NETS, NO_CONNECT, project_dir=os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
    single = [n for n, p in NETS.items() if len(p) < 2]; print("Ein-Pin-Netze:", single)
