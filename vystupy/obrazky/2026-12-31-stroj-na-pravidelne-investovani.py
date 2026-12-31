"""3D ilustrace „stroj na pravidelné investování“ v barvách a stylu bannerů Portu (fialová scéna, limetkovo-zelené mince).

Scéna se staví a renderuje v Blenderu (Cycles) přes balíček bpy: pip install bpy (Python 3.13).
Spouštěj z kořene: python vystupy/obrazky/2026-12-31-stroj-na-pravidelne-investovani.py <vystup.png> [sirka] [vzorky]
"""
import json
import math
import os
import random
import sys

import bpy
from mathutils import Euler, Matrix, Vector

VYSTUP = os.path.abspath(sys.argv[1])
SIRKA = int(sys.argv[2]) if len(sys.argv) > 2 else 2560
VZORKY = int(sys.argv[3]) if len(sys.argv) > 3 else 200
FONTY = os.path.abspath("nastroje/fonty")
random.seed(7)

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
col = sc.collection
PI = math.pi


# ---------- materiály ----------
def lin(h):
    h = h.lstrip("#")
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in c) + (1,)


def mat(jmeno, barva, kov=0.0, drsnost=.4, lak=0.0, emise=0.0):
    m = bpy.data.materials.new(jmeno)
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = lin(barva)
    b.inputs["Metallic"].default_value = kov
    b.inputs["Roughness"].default_value = drsnost
    b.inputs["Coat Weight"].default_value = lak
    b.inputs["Coat Roughness"].default_value = .12
    if emise:
        b.inputs["Emission Color"].default_value = lin(barva)
        b.inputs["Emission Strength"].default_value = emise
    return m


M_TELO = mat("telo", "#5A3DB8", .35, .34, .5)
M_TMAVA = mat("tmava", "#2E1F5E", .45, .36, .4)
M_KOLO = mat("kolo", "#B9A4F4", .55, .28, .3)
M_KOLO2 = mat("kolo2", "#7C58DC", .45, .28, .4)
M_LEM = mat("lem", "#D6CAFF", .7, .24)
M_SROUB = mat("sroub", "#DAD5FF", .9, .25)
M_ZELENA = mat("zelena", "#1DB64A", .25, .3, .6)
M_LIMETKA = mat("limetka", "#B4D62F", .25, .3, .5)
M_PAPIR = mat("papir", "#F4F1FF", 0, .6)
M_STUL = mat("deska", "#5B45C9", .1, .4, .4)
M_TEXT = mat("text", "#241B57", 0, .5)
M_LINKA = mat("linka", "#C9C2EC", 0, .6)
M_KREM = mat("krem", "#D9CBBB", 0, .7)
M_LIST = mat("list", "#1E9C46", 0, .42, .3)
M_KNIHA1 = mat("kniha1", "#4A35B0", 0, .5, .2)
M_KNIHA2 = mat("kniha2", "#8E7BEA", 0, .5, .2)
M_POHYB = mat("pohyb", "#D8F07A", 0, .5, 0, 2.2)

# mince: každá má náhodný odstín mezi limetkovou a zelenou, jako přechod v nadpisech
M_MINCE = mat("mince", "#6CC63A", .22, .27, .5)
nt = M_MINCE.node_tree
info, ramp = nt.nodes.new("ShaderNodeObjectInfo"), nt.nodes.new("ShaderNodeValToRGB")
ramp.color_ramp.elements[0].color = lin("#C9E233")
ramp.color_ramp.elements[1].color = lin("#2CC257")
nt.links.new(info.outputs["Random"], ramp.inputs["Fac"])
nt.links.new(ramp.outputs["Color"], nt.nodes["Principled BSDF"].inputs["Base Color"])
nt.links.new(ramp.outputs["Color"], nt.nodes["Principled BSDF"].inputs["Emission Color"])
nt.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = .06  # aby pod sklem nešedly

M_SKLO = bpy.data.materials.new("sklo")
M_SKLO.use_nodes = True
nt = M_SKLO.node_tree
b = nt.nodes["Principled BSDF"]
b.inputs["Base Color"].default_value = lin("#F1EEFF")
b.inputs["Roughness"].default_value = .02
b.inputs["Transmission Weight"].default_value = 1
b.inputs["IOR"].default_value = 1.38
pruhl, mix, cesta = nt.nodes.new("ShaderNodeBsdfTransparent"), nt.nodes.new("ShaderNodeMixShader"), nt.nodes.new("ShaderNodeLightPath")
nt.links.new(cesta.outputs["Is Shadow Ray"], mix.inputs[0])  # sklo nevrhá tvrdý stín
nt.links.new(b.outputs[0], mix.inputs[1])
nt.links.new(pruhl.outputs[0], mix.inputs[2])
nt.links.new(mix.outputs[0], nt.nodes["Material Output"].inputs[0])


# ---------- tvary ----------
def pridej(jmeno, data, m, loc=(0, 0, 0), rot=(0, 0, 0), rodic=None):
    o = bpy.data.objects.new(jmeno, data)
    col.objects.link(o)
    o.location, o.rotation_euler = loc, rot
    if m:
        data.materials.append(m)
    o.parent = rodic
    return o


def zaobli(o, w=.03, seg=4):
    md = o.modifiers.new("b", "BEVEL")
    md.width, md.segments, md.limit_method, md.angle_limit = w, seg, "ANGLE", .6
    md.harden_normals = True
    for p in o.data.polygons:
        p.use_smooth = True
    return o


def kvadr(x0, x1, y0, y1, z0, z1, m, w=.04, **kw):
    s = Vector((x1 - x0, y1 - y0, z1 - z0)) / 2
    me = bpy.data.meshes.new("k")
    v = [(a * s.x, b_ * s.y, c * s.z) for a in (-1, 1) for b_ in (-1, 1) for c in (-1, 1)]
    me.from_pydata(v, [], [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)])
    return zaobli(pridej("kvadr", me, m, ((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2), **kw), w)


def rotacni(profil, m, loc=(0, 0, 0), rot=(0, 0, 0), n=96, uzavri=False, rodic=None):
    """Rotační těleso kolem osy z z profilu [(r, z)]."""
    v, f = [], []
    for r, z in profil:
        v += [(r * math.cos(2 * PI * i / n), r * math.sin(2 * PI * i / n), z) for i in range(n)]
    k = len(profil)
    for j in range(k if uzavri else k - 1):
        for i in range(n):
            a, c = j * n, ((j + 1) % k) * n
            f.append((a + i, a + (i + 1) % n, c + (i + 1) % n, c + i))
    me = bpy.data.meshes.new("r")
    me.from_pydata(v, [], f)
    me.validate()
    for p in me.polygons:
        p.use_smooth = True
    o = pridej("rotacni", me, m, loc, rot, rodic)
    bpy.context.view_layer.objects.active = o
    o.select_set(True)
    bpy.ops.object.shade_auto_smooth(angle=.6)
    o.select_set(False)
    return o


def valec(r, h, m, loc, rot=(PI / 2, 0, 0), w=.025, rodic=None):
    """Válec se zaoblenou hranou; výchozí osa míří ke kameře (−y), počátek je zadní strana."""
    p = [(.0001, 0), (r - w, 0)]
    p += [(r - w + w * math.sin(a), w - w * math.cos(a)) for a in (PI / 8, PI / 4, 3 * PI / 8, PI / 2)]
    p += [(r - w + w * math.cos(a), h - w + w * math.sin(a)) for a in (0, PI / 8, PI / 4, 3 * PI / 8, PI / 2)]
    p += [(.0001, h)]
    return rotacni(p, m, loc, rot, rodic=rodic)


def plocha(smycky, vyska, m, loc, rot=(PI / 2, 0, 0), bevel=.012, rodic=None):
    """Vytažený 2D tvar s otvory (smyčky bodů)."""
    cu = bpy.data.curves.new("p", "CURVE")
    cu.dimensions, cu.fill_mode = "2D", "BOTH"
    cu.extrude, cu.bevel_depth, cu.bevel_resolution = vyska / 2, bevel, 3
    for s in smycky:
        sp = cu.splines.new("POLY")
        sp.points.add(len(s) - 1)
        for q, (x, y) in zip(sp.points, s):
            q.co = (x, y, 0, 1)
        sp.use_cyclic_u = True
    return pridej("plocha", cu, m, loc, rot, rodic)


def napis(t, velikost, m, loc, rot, rez="Bold", vyska=.002, zarovnani="LEFT", rodic=None):
    cu = bpy.data.curves.new("t", "FONT")
    cu.font = bpy.data.fonts.load(f"{FONTY}/RethinkSans-{rez}.ttf", check_existing=True)
    cu.body, cu.size, cu.extrude, cu.align_x, cu.align_y = t, velikost, vyska, zarovnani, "CENTER"
    return pridej("napis", cu, m, loc, rot, rodic)


def trubka(body, r, m, rodic=None, loc=(0, 0, 0), rot=(0, 0, 0), cyklicka=False):
    cu = bpy.data.curves.new("c", "CURVE")
    cu.dimensions, cu.bevel_depth, cu.bevel_resolution, cu.use_fill_caps = "3D", r, 6, True
    sp = cu.splines.new("NURBS")
    sp.points.add(len(body) - 1)
    for q, c in zip(sp.points, body):
        q.co = (*c, 1)
    sp.use_endpoint_u, sp.use_cyclic_u, sp.order_u, sp.resolution_u = not cyklicka, cyklicka, 3, 12
    return pridej("trubka", cu, m, loc, rot, rodic)


def kruh(r, n=72, cx=0, cy=0):
    return [(cx + r * math.cos(2 * PI * i / n), cy + r * math.sin(2 * PI * i / n)) for i in range(n)]


def sroub(x, y, z, r=.05):
    valec(r, .035, M_SROUB, (x, y, z), w=.012)
    plocha([kruh(r * .52, 6)], .006, M_TMAVA, (x, y - .036, z), bevel=.002)


# ---------- ozubená kola ----------
def ozubene(x, y, z, r, zubu, faze, m, sirka=.17, paprsku=5):
    mod = 2 * r / zubu
    ven, dov = r + mod * .95, r - mod * 1.1
    s, krok = [], 2 * PI / zubu
    for i in range(zubu):
        a = faze + i * krok
        for d, rr in ((-.30, dov), (-.17, ven), (.17, ven), (.30, dov)):
            s.append((rr * math.cos(a + d * krok), rr * math.sin(a + d * krok)))
    okna, vni, vnj = [], dov * .80, dov * .40
    for i in range(paprsku):
        a0, a1 = faze + 2 * PI * i / paprsku, faze + 2 * PI * (i + 1) / paprsku
        tl = .062 * r / .44  # polovina tloušťky paprsku
        po, pi_ = tl / vni, tl / vnj
        o = [(vni * math.cos(a0 + po + (a1 - a0 - 2 * po) * t / 14), vni * math.sin(a0 + po + (a1 - a0 - 2 * po) * t / 14)) for t in range(15)]
        o += [(vnj * math.cos(a1 - pi_ - (a1 - a0 - 2 * pi_) * t / 8), vnj * math.sin(a1 - pi_ - (a1 - a0 - 2 * pi_) * t / 8)) for t in range(9)]
        okna.append(o)
    plocha([s] + okna, sirka - .03, m, (x, y, z), bevel=.013)
    plocha([kruh(dov * .97), kruh(dov * .86)], sirka + .02, m, (x, y, z), bevel=.012)
    valec(dov * .33, sirka + .10, m, (x, y + sirka / 2, z), w=.02)
    valec(dov * .19, sirka + .16, M_SROUB, (x, y + sirka / 2, z), w=.02)


# zuby do sebe zapadají: fáze dalšího kola se počítá z předchozího
A, RA, NA = (-.55, 2.06), .48, 24
smer = math.atan2(-.78, .50)
RB, NB = .44, 22
B = (A[0] + (RA + RB) * math.cos(smer), A[1] + (RA + RB) * math.sin(smer))
fa = smer
fb = smer + PI + PI / NB
smer2 = math.atan2(-.50, -.86)
RC, NC = .36, 18
C = (B[0] + (RB + RC) * math.cos(smer2), B[1] + (RB + RC) * math.sin(smer2))
posun = (fb - smer2) % (2 * PI / NB)
fc = smer2 + PI - posun * RB / RC + PI / NC
YK = -.30
ozubene(A[0], YK, A[1], RA, NA, fa, M_KOLO, paprsku=6)
ozubene(B[0], YK, B[1], RB, NB, fb, M_KOLO2, paprsku=6)
ozubene(C[0], YK, C[1], RC, NC, fc, M_KOLO, paprsku=5)

# ---------- tělo stroje ----------
kvadr(-2.02, 1.0, -.85, .85, 0, .15, M_TMAVA, .05)
kvadr(-1.90, .88, -.75, .75, .13, .33, M_TELO, .05)
kvadr(-1.92, .90, -.765, .765, .135, .165, M_LEM, .01)
for x in (-1.72, .70):
    sroub(x, -.75, .235, .05)
kvadr(-1.18, .42, -.02, .62, .30, 2.62, M_TMAVA, .07)
kvadr(-1.26, -1.08, -.22, .66, .30, 2.55, M_TELO, .05)
kvadr(.30, .50, -.22, .66, .30, 1.90, M_TELO, .05)
for z in (2.36, .55):
    sroub(-1.17, -.22, z, .038)
sroub(.40, -.22, .55, .038)
kvadr(-1.28, .52, -.24, .68, .31, .40, M_LEM, .02)
for z in (.55, .72):
    valec(.045, 1.5, M_SROUB, (-1.1, -.12, z), (0, PI / 2, 0), w=.01)

# límec a skleněná násypka
NX, NY = -.60, .28
rotacni([(.0001, 2.58), (.62, 2.58), (.66, 2.61), (.66, 2.84), (.62, 2.88), (.0001, 2.88)], M_TELO, (NX, NY, 0))
rotacni([(.60, 2.86), (.70, 2.86), (.72, 2.89), (.70, 2.93), (.52, 2.95), (.44, 2.95)], M_LEM, (NX, NY, 0))
rotacni([(.60, 2.60), (.69, 2.60), (.70, 2.63), (.69, 2.66), (.60, 2.66)], M_LEM, (NX, NY, 0))
for a in (-2.35, -PI / 2, -.8):
    valec(.045, .05, M_SROUB, (NX + .645 * math.cos(a), NY + .645 * math.sin(a), 2.75), (PI / 2, 0, a + PI / 2), w=.012)
D0, D1, RD0, RD1, T = 2.93, 3.70, .46, 1.02, .035
rotacni([(RD0, D0), (RD1, D1), (RD1 - .005, D1 + .025), (RD1 - T, D1 + .025), (RD1 - T - .01, D1), (RD0 - T, D0 + .02)],
        M_SKLO, (NX, NY, 0), uzavri=True, n=128)
rotacni([(RD1 + .012, D1 - .015), (RD1 + .03, D1 + .012), (RD1 + .012, D1 + .04), (RD1 - T - .005, D1 + .04), (RD1 - T - .015, D1 + .015), (RD1 - T, D1 - .012)],
        M_LEM, (NX, NY, 0), uzavri=True, n=128)

# kryt převodu a skluz
KX, KZ = .16, 2.32
valec(.50, .52, M_TELO, (KX, .30, KZ), w=.05)
plocha([kruh(.47), kruh(.36)], .03, M_LEM, (KX, -.225, KZ), bevel=.01)
ozubene(KX, -.27, KZ, .235, 13, .2, M_KOLO, .10, 5)
valec(.40, .55, M_TELO, (.72, .35, 1.66), w=.05)
plocha([kruh(.37), kruh(.29)], .03, M_LEM, (.72, -.205, 1.66), bevel=.01)
valec(.12, .10, M_SROUB, (.72, -.19, 1.66), w=.02)
for i in range(6):
    a = i * PI / 3 + .3
    valec(.026, .03, M_SROUB, (.72 + .33 * math.cos(a), -.215, 1.66 + .33 * math.sin(a)), w=.008)


def skluz():
    """Zúžený skluz se zaobleným průřezem podél křivky, na konci otevřený dolů."""
    P = [Vector(p) for p in ((.05, 2.56), (.55, 2.66), (1.02, 2.62), (1.42, 2.44), (1.70, 2.16))]

    def bod(t):
        q = [p.copy() for p in P]
        while len(q) > 1:
            q = [a.lerp(b_, t) for a, b_ in zip(q, q[1:])]
        return q[0]

    n, prurez = 48, []
    for k in range(40):  # superelipsa
        a = 2 * PI * k / 40
        prurez.append((math.copysign(abs(math.cos(a)) ** .5, math.cos(a)), math.copysign(abs(math.sin(a)) ** .5, math.sin(a))))
    v, f = [], []

    def prstenec(t, zmensi=0.0):
        p, d = bod(t), (bod(min(1, t + .01)) - bod(max(0, t - .01))).normalized()
        no = Vector((-d.y, d.x))
        w, h = .33 - .10 * t - zmensi, .235 - .085 * t - zmensi
        for a, b_ in prurez:
            v.append((p.x + no.x * b_ * h, .02 + a * w, p.y + no.y * b_ * h))
    for i in range(n + 1):
        prstenec(i / n)
    for i in range(n, n - 16, -1):  # vnitřní stěna u ústí
        prstenec(i / n, .032)
    r = n + 1 + 16
    for j in range(r - 1):
        for k in range(40):
            f.append((j * 40 + k, j * 40 + (k + 1) % 40, (j + 1) * 40 + (k + 1) % 40, (j + 1) * 40 + k))
    f.append(tuple(range(39, -1, -1)))
    f.append(tuple((r - 1) * 40 + k for k in range(40)))
    me = bpy.data.meshes.new("s")
    me.from_pydata(v, [], f)
    for p in me.polygons:
        p.use_smooth = True
    me.materials.append(M_KOLO2)
    o = pridej("skluz", me, None)
    zaobli(o, .012, 3)
    p, d = bod(.985), (bod(1) - bod(.98)).normalized()
    no = Vector((-d.y, d.x))
    w, h = .235, .153
    trubka([(p.x + no.x * b_ * h, .02 + a * w, p.y + no.y * b_ * h) for a, b_ in prurez], .022, M_LEM, cyklicka=True)


skluz()

# disk „opakovat“
OX, OZ, OY = -1.36, 1.46, -.36
kvadr(-1.62, -1.10, -.42, .10, .30, 1.40, M_TELO, .06)
kvadr(-1.66, -1.06, -.46, .14, .31, .42, M_LEM, .02)
valec(.56, .24, M_TELO, (OX, OY, OZ), w=.05)
plocha([kruh(.53, 96), kruh(.455, 96)], .03, M_LEM, (OX, OY - .245, OZ), bevel=.012)
for i in range(8):
    a = i * PI / 4 + PI / 8
    valec(.022, .03, M_TMAVA, (OX + .492 * math.cos(a), OY - .255, OZ + .492 * math.sin(a)), w=.006)


def sipka(a0):
    r0, r1, a1 = .205, .300, a0 + 2.05
    s = [(r1 * math.cos(a0 + (a1 - a0) * i / 24), r1 * math.sin(a0 + (a1 - a0) * i / 24)) for i in range(25)]
    s += [(.375 * math.cos(a1), .375 * math.sin(a1)), (.262 * math.cos(a1 + .66), .262 * math.sin(a1 + .66)), (.13 * math.cos(a1), .13 * math.sin(a1))]
    s += [(r0 * math.cos(a1 - (a1 - a0) * i / 24), r0 * math.sin(a1 - (a1 - a0) * i / 24)) for i in range(25)]
    return [(-x, y) for x, y in s]  # po směru hodin


plocha([sipka(.15)], .05, M_LIMETKA, (OX, OY - .26, OZ), bevel=.012)
plocha([sipka(.15 + PI)], .05, M_ZELENA, (OX, OY - .26, OZ), bevel=.012)

# ---------- sklenice ----------
JX, JY = 1.74, -.35
R, t = .70, .045
vnejsi = [(.0001, .0), (.56, .0), (.65, .03), (R, .11), (R, 1.22), (.67, 1.34), (.58, 1.42), (.55, 1.46), (.55, 1.50), (.585, 1.515), (.585, 1.545),
          (.555, 1.56), (.555, 1.60), (.585, 1.615), (.585, 1.645), (.555, 1.66), (.555, 1.72)]
vnitrni = [(.515, 1.72), (.515, 1.46), (.54, 1.40), (.63, 1.32), (R - t, 1.21), (R - t, .15), (.60, .085), (.0001, .075)]


def vyhlad(p, kolik=3):
    """Zaoblí lomený profil (Chaikin), krajní body nechá."""
    for _ in range(kolik):
        q = [p[0]]
        for (a, b_), (c, d) in zip(p, p[1:]):
            q += [(.75 * a + .25 * c, .75 * b_ + .25 * d), (.25 * a + .75 * c, .25 * b_ + .75 * d)]
        p = q + [p[-1]]
    return p


sklen = rotacni(vyhlad(vnejsi) + vyhlad(vnitrni), M_SKLO, (JX, JY, .003), n=128)
# etiketa se zeleným grafem, ohnutá kolem sklenice
etiketa = bpy.data.objects.new("etiketa", None)


def ohnuty(x, z, r):
    a = x / r
    return (JX + r * math.sin(a), JY - r * math.cos(a), z)


def ohnuta_plocha(obrys, m, r, tl=.006):
    """Vodorovně jemně dělený tvar definovaný funkcemi dolní/horní hrany → ohnutý pás."""
    x0, x1, dolni, horni = obrys
    n, v, f = 40, [], []
    for i in range(n + 1):
        x = x0 + (x1 - x0) * i / n
        v += [ohnuty(x, dolni(x), r), ohnuty(x, horni(x), r), ohnuty(x, dolni(x), r + tl), ohnuty(x, horni(x), r + tl)]
    for i in range(n):
        a, c = 4 * i, 4 * i + 4
        f += [(a + 2, c + 2, c + 3, a + 3), (a, a + 1, c + 1, c), (a + 1, a + 3, c + 3, c + 1), (a, c, c + 2, a + 2)]
    f += [(0, 2, 3, 1), (4 * n, 4 * n + 1, 4 * n + 3, 4 * n + 2)]
    me = bpy.data.meshes.new("e")
    me.from_pydata(v, [], f)
    return pridej("ohnuta", me, m)


ex, ez, rr = .46, .70, .07


def roh(x):
    d = max(0, abs(x) - (ex - rr))
    return rr - math.sqrt(max(0, rr * rr - d * d))


ohnuta_plocha((-ex, ex, lambda x: ez - .37 + roh(x), lambda x: ez + .37 - roh(x)), M_PAPIR, R + .004)
for i, (h, m) in enumerate(((.12, M_KOLO2), (.19, M_KOLO2), (.27, M_ZELENA), (.37, M_LIMETKA))):
    x = -.27 + i * .165
    ohnuta_plocha((x - .052, x + .052, lambda x_: ez - .27, lambda x_, h=h: ez - .27 + h), m, R + .010, .012)


def krivka(x):
    u = (x + .33) / .60
    return ez - .06 + .29 * u ** 1.7


body = [ohnuty(-.33 + .56 * i / 14, krivka(-.33 + .56 * i / 14), R + .024) for i in range(15)]
trubka(body, .016, M_TEXT)
hx, hz = .30, krivka(.27) + .025
sm = Vector((.62, .78)).normalized()
kolmo = Vector((-sm.y, sm.x))
sp_ = [Vector((hx, hz)) + sm * .03, Vector((hx, hz)) - sm * .13 + kolmo * .085, Vector((hx, hz)) - sm * .13 - kolmo * .085]
me = bpy.data.meshes.new("h")
me.from_pydata([ohnuty(p.x, p.y, R + q) for q in (.012, .034) for p in sp_], [], [(0, 1, 2), (3, 5, 4), (0, 3, 4, 1), (1, 4, 5, 2), (2, 5, 3, 0)])
pridej("hrot", me, M_TEXT)


# ---------- mince ----------
RM, HM = .185, .050


def sit_mince():
    p = [(.0001, HM / 2 - .013), (RM * .78, HM / 2 - .013), (RM * .82, HM / 2), (RM * .94, HM / 2), (RM * .985, HM / 2 - .005), (RM, HM / 2 - .012)]
    p += [(r, -z) for r, z in reversed(p)]
    o = rotacni(p[::-1], M_MINCE, n=64)
    kusy = [o]
    for s in (1, -1):
        kusy.append(napis("Kč", RM * 1.0, M_MINCE, (0, 0, s * (HM / 2 - .008)), (0 if s > 0 else PI, 0, 0), vyska=.012, zarovnani="CENTER"))
    dg = bpy.context.evaluated_depsgraph_get()
    v, f, hl = [], [], []
    for k in kusy:
        dg.update()
        e = k.evaluated_get(dg).to_mesh()
        z0 = len(v)
        v += [k.matrix_basis @ x.co for x in e.vertices]
        f += [[z0 + i for i in q.vertices] for q in e.polygons]
        hl += [k is o and len(q.vertices) == 4 for q in e.polygons]
    for k in kusy:
        bpy.data.objects.remove(k)
    me = bpy.data.meshes.new("mince")
    me.from_pydata(v, [], f)
    me.materials.append(M_MINCE)
    me.shade_smooth()
    me.set_sharp_from_angle(angle=.5)
    return me


MINCE = sit_mince()


MINCE_JSON = os.path.splitext(os.path.abspath(__file__))[0] + "-mince.json"  # uložené polohy mincí, smazáním se nasypou znovu
PAMET = json.load(open(MINCE_JSON)) if os.path.exists(MINCE_JSON) else {}


def nasyp(pocet, x, y, z0, polomer, steny, snimku=260):
    """Fyzikální nasypání mincí do nádoby v desetinásobném měřítku; steny = [(r0, z0, r1, z1)]."""
    S = 10
    klic = f"{pocet}-{x}"
    if klic in PAMET:
        for radek in PAMET[klic]:
            pridej("mince", MINCE, None).matrix_world = Matrix(radek)
        return
    pom = bpy.data.scenes.new("sim")
    bpy.context.window_manager  # noqa: B018
    with bpy.context.temp_override(scene=pom, view_layer=pom.view_layers[0]):
        bpy.ops.rigidbody.world_add()
        w = pom.rigidbody_world
        w.collection = bpy.data.collections.new("rb")
        w.substeps_per_frame, w.solver_iterations = 20, 30
        w.point_cache.frame_end = snimku
        pom.gravity = (0, 0, -60)

        def telo(o, typ, tvar):
            w.collection.objects.link(o)
            o.rigid_body.type, o.rigid_body.collision_shape = typ, tvar
            o.rigid_body.friction, o.rigid_body.restitution = .45, .05
            o.rigid_body.use_margin, o.rigid_body.collision_margin = True, .01

        def bedna(sx, sy, sz, M):
            me = bpy.data.meshes.new("b")
            me.from_pydata([(a * sx, b_ * sy, c * sz) for a in (-1, 1) for b_ in (-1, 1) for c in (-1, 1)], [],
                           [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)])
            o = bpy.data.objects.new("b", me)
            pom.collection.objects.link(o)
            o.matrix_world = M
            telo(o, "PASSIVE", "BOX")
        bedna(12, 12, 2, Matrix.Translation((0, 0, z0 * S - 2)))
        n = 28
        for r0, za, r1, zb in steny:
            for i in range(n):
                a = 2 * PI * i / n
                e, tn, zz = Vector((math.cos(a), math.sin(a), 0)), Vector((-math.sin(a), math.cos(a), 0)), Vector((0, 0, 1))
                podel = e * (r1 - r0) + zz * (zb - za)
                nor = tn.cross(podel).normalized()
                stred = e * (r0 + r1) / 2 * S + zz * (za + zb) / 2 * S + nor * 1.0
                M = Matrix((tn, podel.normalized(), nor)).transposed().to_4x4()
                M.translation = stred
                bedna(max(r0, r1) * S * math.tan(PI / n) * 1.15, podel.length * S / 2 * 1.02, 1.0, M)
        mince = []
        vm = bpy.data.meshes.new("vm")
        k = 20
        vm.from_pydata([(RM * S * math.cos(2 * PI * i / k), RM * S * math.sin(2 * PI * i / k), s * HM * S / 2) for s in (-1, 1) for i in range(k)], [],
                       [tuple(range(k - 1, -1, -1)), tuple(range(k, 2 * k))] + [(i, (i + 1) % k, k + (i + 1) % k, k + i) for i in range(k)])
        for i in range(pocet):
            o = bpy.data.objects.new("sm", vm)
            pom.collection.objects.link(o)
            rr_, aa = polomer * math.sqrt(random.random()) * .5, random.random() * 2 * PI
            o.location = (rr_ * math.cos(aa) * S, rr_ * math.sin(aa) * S, (z0 + .3 + i * .075) * S)
            o.rotation_euler = (random.uniform(-.7, .7), random.uniform(-.7, .7), random.random() * 6)
            telo(o, "ACTIVE", "CONVEX_HULL")
            mince.append(o)
        for fr in range(1, snimku + 1):
            pom.frame_set(fr)
        dg = pom.view_layers[0].depsgraph
        dg.update()
        mats = [o.evaluated_get(dg).matrix_world.copy() for o in mince]
    n_ok = 0
    for M in mats:
        p = M.translation / S
        if p.z < z0 - .05 or math.hypot(p.x, p.y) > max(max(s[0], s[2]) for s in steny) + .05:
            continue
        o = pridej("mince", MINCE, None)
        o.matrix_world = Matrix.Translation((x + p.x, y + p.y, p.z)) @ M.to_quaternion().to_matrix().to_4x4()
        PAMET.setdefault(klic, []).append([list(r_) for r_ in o.matrix_world])
        n_ok += 1
    bpy.data.scenes.remove(pom)
    print("mince", n_ok, "/", pocet)


nasyp(int(os.environ.get("JAR", 150)), JX, JY, .082, .55, [(R - t - .01, .05, R - t - .01, 1.26), (R - t - .01, 1.26, .51, 1.46), (.51, 1.44, .51, 14)], 420)
nasyp(int(os.environ.get("HOP", 125)), NX, NY, D0 + .02, .5, [(RD0 - T - .012, D0, RD1 - T - .015, D1), (RD1 - T + .1, D1 + .12, RD1 - T + .1, 14)], 420)

if not os.path.exists(MINCE_JSON):
    json.dump({k: [[[round(c, 4) for c in r_] for r_ in m_] for m_ in v] for k, v in PAMET.items()}, open(MINCE_JSON, "w"))

# padající mince s čárkami pohybu
FX, FZ = 1.76, 1.93
o = pridej("mince", MINCE, None, (FX, -.12, FZ), (PI / 2 - .12, .22, .28))
for s in (1, -1):
    for q, d in ((.29, .55), (.37, .38)):
        trubka([(FX + s * q * math.cos(a), -.12, FZ + q * math.sin(a)) for a in [-d + 2 * d * i / 8 for i in range(9)]], .008, M_POHYB)

# ---------- kalendář ----------
kal = bpy.data.objects.new("kal", None)
col.objects.link(kal)
kal.location, kal.rotation_euler = (-3.02, -.05, .0), (0, 0, math.radians(17))
sklon = -math.radians(9)
W, H = 1.62, 2.62
deska = bpy.data.objects.new("deska", None)
col.objects.link(deska)
deska.parent, deska.rotation_euler, deska.location = kal, (sklon, 0, 0), (0, -.45, .03)


def na_desce(o):
    o.parent = deska
    return o


na_desce(kvadr(-W / 2 - .06, W / 2 + .06, 0, .05, 0, H + .06, M_STUL, .03))
for i in range(3):
    na_desce(kvadr(-W / 2, W / 2, -.016 - i * .014, -.004 - i * .014, .14 + .012 * i, H, M_PAPIR, .005))
zada = kvadr(-W / 2 - .06, W / 2 + .06, -.025, .025, 0, H + .05, M_STUL, .03)
zada.parent, zada.rotation_euler, zada.location = kal, (-sklon * 1.0, 0, 0), (0, .36 + .0, H / 2)
YP = -.050
RX = (PI / 2, 0, 0)
radky = [("Leden", 2.10), ("Únor", 1.66), ("Březen", 1.22), ("Duben", .78), ("…", .42)]
for s, z in radky:
    napis(s, .30, M_TEXT, (-W / 2 + .17, YP, z), RX, "SemiBold", rodic=deska)
for z in (1.88, 1.44, 1.00, .56):
    na_desce(kvadr(-W / 2 + .14, W / 2 - .14, YP - .003, YP, z - .006, z + .006, M_LINKA, .001))
q = .125
CX, CZ = W / 2 - .33, 2.10
plocha([[(-q, -q), (q, -q), (q, q), (-q, q)], [(-q + .022, -q + .022), (q - .022, -q + .022), (q - .022, q - .022), (-q + .022, q - .022)]],
       .006, M_KOLO2, (CX, YP - .004, CZ), RX, .002, deska)
plocha([[(-.115, .015), (-.065, .065), (-.015, .010), (.150, .215), (.205, .170), (-.010, -.095)]], .02, M_ZELENA, (CX, YP - .016, CZ), RX, .006, deska)
for i in range(11):
    x = -W / 2 + .13 + i * (W - .26) / 10
    trubka([(x, .02 + .085 * math.cos(a) - .02, H - .02 + .10 * math.sin(a)) for a in [2 * PI * k / 12 for k in range(12)]], .015, M_LEM, deska, cyklicka=True)
    na_desce(valec(.027, .004, M_TEXT, (x, YP + .003, H - .10), w=.001))

# ---------- pozadí: knihy a rostlina ----------
PX, PY = 3.35, 1.75
for i, (m, w, r) in enumerate(((M_KNIHA1, 1.55, .04), (M_KNIHA2, 1.42, -.06), (M_KNIHA1, 1.48, .02))):
    o = kvadr(PX - w / 2, PX + w / 2, PY - .5, PY + .5, i * .24, i * .24 + .225, m, .03)
    o.rotation_euler = (0, 0, r)
    o = kvadr(PX - w / 2 + .03, PX + w / 2 + .012, PY - .47, PY + .47, i * .24 + .035, i * .24 + .19, M_PAPIR, .01)
    o.rotation_euler = (0, 0, r)
rotacni([(.0001, .72), (.34, .72), (.38, .75), (.48, 1.44), (.50, 1.47), (.47, 1.50), (.43, 1.47), (.40, 1.38), (.0001, 1.38)], M_KREM, (PX, PY, 0))


def list_(az, delka, zvedni, sirka, z0):
    v, f, n = [], [], 18
    for i in range(n + 1):
        u = i / n
        dal = delka * (math.sin(u * 1.35) / math.sin(1.35)) * .85
        vys = zvedni * (1.75 * u - .95 * u * u)
        w = sirka * math.sin(PI * min(1, u * 1.02) ** 1.25) ** .8 if u > .16 else sirka * .06
        for s, k in ((-1, .10), (-.5, .035), (0, 0), (.5, .035), (1, .10)):
            v.append((dal, s * w, vys + k * w * 2.2))
    for i in range(n):
        for k in range(4):
            f.append((i * 5 + k, i * 5 + k + 1, i * 5 + k + 6, i * 5 + k + 5))
    me = bpy.data.meshes.new("l")
    me.from_pydata(v, [], f)
    me.shade_smooth()
    o = pridej("list", me, M_LIST, (PX, PY, z0), (0, 0, az))
    o.modifiers.new("t", "SOLIDIFY").thickness = .012
    o.modifiers.new("s", "SUBSURF").render_levels = 1


for i in range(17):
    v_ = i % 3
    list_(i * 2.399 + .4, (1.05, .85, .5)[v_] * random.uniform(.9, 1.1), (.95, 1.5, 1.95)[v_] * random.uniform(.92, 1.08), random.uniform(.17, .23), 1.36)


# ---------- podlaha a pozadí (přechod podle polohy v obrazu) ----------
def prechod(nt_):
    """Tmavě modrofialová nahoře → fialová dole, vpravo dole purpurová záře."""
    N, L = nt_.nodes, nt_.links
    tc, sep = N.new("ShaderNodeTexCoord"), N.new("ShaderNodeSeparateXYZ")
    L.new(tc.outputs["Window"], sep.inputs[0])
    r = N.new("ShaderNodeValToRGB")
    r.color_ramp.interpolation = "EASE"
    e = r.color_ramp.elements
    e[0].position, e[0].color = .0, lin("#4B2F85")
    e[1].position, e[1].color = 1.0, lin("#1C1638")
    s = e.new(.45)
    s.color = lin("#35255F")
    L.new(sep.outputs["Y"], r.inputs[0])

    def zare(cx, cy, rx, ry, barva, sila, vstup):
        mp, gr, ra, mx = N.new("ShaderNodeMapping"), N.new("ShaderNodeTexGradient"), N.new("ShaderNodeMath"), N.new("ShaderNodeMix")
        mp.vector_type = "TEXTURE"
        mp.inputs["Location"].default_value, mp.inputs["Scale"].default_value = (cx, cy, 0), (rx, ry, 1)
        L.new(tc.outputs["Window"], mp.inputs[0])
        oddel = N.new("ShaderNodeSeparateXYZ")
        slozit = N.new("ShaderNodeCombineXYZ")
        L.new(mp.outputs[0], oddel.inputs[0])
        L.new(oddel.outputs[0], slozit.inputs[0])
        L.new(oddel.outputs[1], slozit.inputs[1])
        gr.gradient_type = "QUADRATIC_SPHERE"
        L.new(slozit.outputs[0], gr.inputs[0])
        ra.operation = "MULTIPLY"
        ra.inputs[1].default_value = sila
        L.new(gr.outputs["Fac"], ra.inputs[0])
        mx.data_type = "RGBA"
        L.new(ra.outputs[0], mx.inputs["Factor"])
        L.new(vstup, mx.inputs[6])
        mx.inputs[7].default_value = lin(barva)
        return mx.outputs[2]
    x = zare(.95, .22, .62, .75, "#7E2BA6", .85, r.outputs["Color"])
    return zare(.42, .55, .55, .62, "#6B4BB4", .6, x)


m = bpy.data.materials.new("pozadi")
m.use_nodes = True
nt = m.node_tree
em = nt.nodes.new("ShaderNodeEmission")
nt.links.new(prechod(nt), em.inputs["Color"])
nt.links.new(em.outputs[0], nt.nodes["Material Output"].inputs[0])
me = bpy.data.meshes.new("pozadi")
me.from_pydata([(-40, 14, -8), (40, 14, -8), (40, 14, 30), (-40, 14, 30)], [], [(0, 1, 2, 3)])
pridej("pozadi", me, m)

m = bpy.data.materials.new("podlaha")
m.use_nodes = True
nt = m.node_tree
bs = nt.nodes["Principled BSDF"]
bs.inputs["Base Color"].default_value = lin("#44297F")
bs.inputs["Roughness"].default_value = .22
bs.inputs["Coat Weight"].default_value = .3
em, mx, geo, sep, mr = (nt.nodes.new(x) for x in ("ShaderNodeEmission", "ShaderNodeMixShader", "ShaderNodeNewGeometry", "ShaderNodeSeparateXYZ", "ShaderNodeMapRange"))
nt.links.new(prechod(nt), em.inputs["Color"])
nt.links.new(geo.outputs["Position"], sep.inputs[0])
nt.links.new(sep.outputs["Y"], mr.inputs["Value"])
mr.inputs["From Min"].default_value, mr.inputs["From Max"].default_value = .6, 5.5
mr.interpolation_type = "SMOOTHSTEP"
nt.links.new(mr.outputs[0], mx.inputs[0])
nt.links.new(bs.outputs[0], mx.inputs[1])
nt.links.new(em.outputs[0], mx.inputs[2])
nt.links.new(mx.outputs[0], nt.nodes["Material Output"].inputs[0])
me = bpy.data.meshes.new("podlaha")
me.from_pydata([(-40, -20, 0), (40, -20, 0), (40, 14, 0), (-40, 14, 0)], [], [(0, 1, 2, 3)])
pridej("podlaha", me, m)


# ---------- světla ----------
def svetlo(loc, cil, velikost, vykon, barva, vy=None):
    la = bpy.data.lights.new("s", "AREA")
    la.energy, la.color, la.size = vykon, lin(barva)[:3], velikost
    if vy:
        la.shape, la.size_y = "RECTANGLE", vy
    o = pridej("s", la, None, loc)
    o.rotation_euler = (Vector(cil) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    o.visible_camera = o.visible_transmission = False
    return o


sc.world = bpy.data.worlds.new("w")
sc.world.use_nodes = True
sc.world.node_tree.nodes["Background"].inputs[0].default_value = lin("#B9A6E6")
sc.world.node_tree.nodes["Background"].inputs[1].default_value = .55
svetlo((-4.2, -5.5, 6.0), (-.4, 0, 1.4), 3.4, 520, "#FFF4E8")
svetlo((4.8, -5.0, 3.6), (.6, 0, 1.3), 2.4, 300, "#FFF4F4", 4)
purpur = svetlo((5.2, 2.6, 4.2), (.5, 0, 1.5), 2.0, 420, "#C254FF", 4)
bez_skla = bpy.data.collections.new("bez_skla")  # purpurové světlo neosvětluje sklenici, dělalo by na ní ostrý odlesk
bez_skla.objects.link(sklen)
bez_skla.collection_objects[0].light_linking.link_state = "EXCLUDE"
purpur.light_linking.receiver_collection = bez_skla
svetlo((-5.4, 2.4, 3.8), (-.8, 0, 1.6), 1.8, 330, "#9A6BFF", 4)
svetlo((0, 1.8, 6.5), (0, 0, 1.5), 3.0, 230, "#FFFFFF")

# ---------- kamera a render ----------
cam = bpy.data.cameras.new("cam")
co = pridej("cam", cam, None, (-.05, -15.5, 2.95))
co.rotation_euler = (Vector((-.05, 0, 1.86)) - co.location).to_track_quat("-Z", "Y").to_euler()
cam.lens, cam.sensor_width = 36 * 15.6 / 8.5, 36
cam.dof.use_dof, cam.dof.focus_distance, cam.dof.aperture_fstop = True, 15.15, .15
sc.camera = co
r = sc.render
r.engine = "CYCLES"
r.resolution_x, r.resolution_y, r.resolution_percentage = SIRKA, round(SIRKA * 9 / 16), 100
sc.cycles.samples, sc.cycles.use_denoising, sc.cycles.denoiser = VZORKY, True, "OPENIMAGEDENOISE"
sc.cycles.adaptive_threshold = .01
sc.cycles.max_bounces, sc.cycles.transmission_bounces, sc.cycles.transparent_max_bounces = 14, 12, 12
sc.cycles.caustics_refractive = sc.cycles.caustics_reflective = False
sc.cycles.sample_clamp_indirect = 6
sc.view_settings.view_transform = "Standard"
r.image_settings.file_format, r.image_settings.color_mode = "PNG", "RGB"
if os.environ.get("VYREZ"):  # x0,x1,y0,y1 v podílech, pro kontrolu detailu
    r.use_border = r.use_crop_to_border = True
    r.border_min_x, r.border_max_x, r.border_min_y, r.border_max_y = map(float, os.environ["VYREZ"].split(","))
r.filepath = VYSTUP
bpy.context.window.scene = sc if bpy.context.window else None
bpy.ops.render.render(write_still=True)
print("hotovo", VYSTUP)
