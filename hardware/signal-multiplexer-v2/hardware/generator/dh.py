"""Zeichenhilfen: setzt Bauteile aus spec.PARTS und beendet Pins passend zum Netz (Versorgung, Blattpin, lokales Label)."""
from schlib import pin_outward
import spec
PINNET = {p: n for n, ps in spec.NETS.items() for p in ps}
SHARED = spec.shared()
STOCK = {"GND", "+5V", "+3V3"}
def pk(n): return n if n in STOCK else "mux:" + n
class D:
    def __init__(self, s): self.s = s; self.used = set()
    def p(self, ref, x, y, rot=0, mirror=None, unit=1):
        sym, val, fp, props = spec.PARTS[ref]
        self.s.place(ref, sym, val, round(x / 1.27) * 1.27, round(y / 1.27) * 1.27, rot=rot, mirror=mirror, unit=unit, props=props); return ref
    def orient(self, ref, want, unit=1):
        """Drehung/Spiegelung suchen, bei der die Pins in die gewuenschten Richtungen zeigen (dx, dy; dy>0 = unten)."""
        sym = self.s.lib.get(spec.PARTS[ref][0])
        for m in (None, "x", "y"):
            for r in (0, 90, 180, 270):
                if all(pin_outward(sym.find_pin(str(k), unit), r, m) == v for k, v in want.items()): return dict(rot=r, mirror=m)
        raise ValueError(f"{ref}: keine Lage fuer {want}")
    def po(self, ref, x, y, want, unit=1): return self.p(ref, x, y, unit=unit, **self.orient(ref, want, unit))
    def at(self, ref, pin, x, y, want=None, unit=1, **kw):
        """Bauteil so setzen, dass Pin auf (x, y) liegt."""
        o = self.orient(ref, want, unit) if want else kw
        self.p(ref, 0, 0, unit=unit, **o); q = self.s.pin(ref, str(pin), unit)
        for s in self.s.symbols:
            if s["ref"] == ref and s["unit"] == unit: s["x"], s["y"] = round(x - q[0], 4), round(y - q[1], 4)
        self.s._fields = self.s._items = self.s._pin_pts = None
        return ref
    def pin(self, ref, k, unit=None): return self.s.pin(ref, str(k), unit)
    def net(self, ref, k): return PINNET[(ref, str(k))]
    def t(self, ref, k, l=2.54, unit=None, shape="bidirectional"):
        """Pin beenden: Versorgungssymbol, hierarchisches Label oder lokales Label."""
        k = str(k)
        if (ref, k) in spec.NO_CONNECT: self.s.nc(ref, k, unit=unit); return
        n = self.net(ref, k)
        if n in spec.POWER: return self.s.stub(ref, k, l, power=pk(n), unit=unit)
        if n in SHARED: return self.s.stub(ref, k, l, hlabel=n, unit=unit, shape=shape)
        return self.s.stub(ref, k, l, label=n, unit=unit)
    def ts(self, ref, ks, l=2.54, unit=None):
        for k in str(ks).split(): self.t(ref, k, l, unit)
    def w(self, *pts):
        out = []
        for q in pts: out.append(self.pin(*q) if isinstance(q[0], str) else q)
        return self.s.wire(*out)
    def end(self, name, x, y, d=(1, 0)):
        """Freies Leitungsende benennen."""
        a = {(1, 0): 0, (-1, 0): 180, (0, -1): 90, (0, 1): 270}[d]
        if name in spec.POWER: self.s.power(pk(name), x, y, rot=self.s._power_rot(pk(name), (-d[0], -d[1])))
        elif name in SHARED: self.s.hlabel(name, x, y, angle=a)
        else: self.s.label(name, x, y, angle=a)
    def flag(self, name, x, y):
        self.s.power(pk(name), x, y) if name not in ("GND", "PGND", "GND24", "SHIELD_LAN") else None
        if name in ("GND", "PGND", "GND24", "SHIELD_LAN"):
            self.s.power("PWR_FLAG", x, y); self.s.wire((x, y), (x, y + 5.08)); self.s.power(pk(name), x, y + 5.08)
        else:
            self.s.wire((x, y), (x, y + 2.54), (x + 7.62, y + 2.54), (x + 7.62, y)); self.s.power("PWR_FLAG", x + 7.62, y)
    def rflag(self, x, y):
        """PWR_FLAG mit kurzer Stichleitung auf eine waagerechte Leitung setzen."""
        self.s.wire((x, y), (x, y - 2.54)); self.s.power("PWR_FLAG", x, y - 2.54)
    def coil(self, ref, a="1", b="8", l=2.54): self.t(ref, a, l); self.t(ref, b, l)
L, R, U, DN = (-1, 0), (1, 0), (0, -1), (0, 1)
