"""Flyer A5 « Chez Coco » (commerce imaginaire). python3 make.py [photo-pizza.png] puis node build.js"""
import math, os, random, sys
random.seed(7)
F = "/home/user/il4N/modeles/assets/fonts"
PHOTO = sys.argv[1] if len(sys.argv) > 1 else ("pizza.png" if os.path.exists("pizza.png") else "")
C, R, B, J, V, N = "#f3e8cd", "#d8412f", "#1d4f6b", "#f4b82e", "#24502c", "#12303f"
W, H = 154, 216
cx, cy, Rp = 77, 104, 44
def P(d, f, x=""): return f'<path d="{d}" fill="{f}" {x}/>'
def L(d, s, w, x=""): return f'<path d="{d}" fill="none" stroke="{s}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {x}/>'
def O(x, y, r, f, s=""): return f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r}" fill="{f}" {s}/>'
def Q(x, y, w, h, f, s=""): return f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" fill="{f}" {s}/>'
def G(x, y, s, body, r=0): return f'<g transform="translate({x} {y}) rotate({r}) scale({s})">{body}</g>'

# ---------- ciel : rayons, ingrédients qui volent, oiseaux
rays = ""
for i, a in enumerate(range(-186, 7, 8)):
    c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); r1 = Rp + 5.6
    if i % 2 == 0: rays += L(f"M{cx+r1*c:.1f} {cy+r1*s:.1f}L{cx+(r1+6.6)*c:.1f} {cy+(r1+6.6)*s:.1f}", R, 2.1)
    else: rays += O(cx+(r1+1.6)*c, cy+(r1+1.6)*s, 1.05, J) + O(cx+(r1+5)*c, cy+(r1+5)*s, .6, R)
basilic = P("M0 6C-5 3 -5 -3 0 -7C5 -3 5 3 0 6Z", V) + L("M0 7.5V-5M0 -1L-2.4 -3M0 -1L2.4 -3M0 2.4L-2.6 .4M0 2.4L2.6 .4", C, .5)
tomate = O(0, 0, 5, R) + "".join(f'<ellipse cx="0" cy="-2.7" rx="1.1" ry="1.5" fill="{J}" transform="rotate({a})"/>' for a in (0, 72, 144, 216, 288)) + f'<circle r="4.2" fill="none" stroke="{C}" stroke-width=".4"/>'
olive = f'<ellipse rx="3.4" ry="2.5" fill="{N}"/><ellipse cx="1.1" rx="1" ry=".9" fill="{R}"/>' + L("M-2 -1.2Q-1 -1.8 0 -1.8", C, .4)
champi = P("M-5 0C-5 -6 5 -6 5 0C3.4 1 2 .6 1.6 .4C1.4 3 2 5 1.4 5.4H-1.4C-2 5 -1.4 3 -1.6 .4C-2 .6 -3.4 1 -5 0Z", C, f'stroke="{B}" stroke-width=".6"') + L("M-3 -1.2C-2 -3 2 -3 3 -1.2", B, .4)
volant = G(15, 78, .8, basilic, -35) + G(137, 77, .8, basilic, 40) + G(11, 104, .72, tomate) + G(143, 101, .72, tomate, 30) + G(24, 64, .8, olive, 20) + G(130, 63.5, .8, olive, -30) + G(17, 124, .72, champi, -18) + G(139.5, 121, .7, champi, 20)
volant += "".join(O(x, y, r, f) for x, y, r, f in [(9, 90, .7, R), (22, 92, .5, J), (146, 88, .7, J), (133, 90, .5, R), (8, 70, .6, J), (147, 68, .6, R), (28, 112, .5, B), (147, 112, .6, B), (7, 116, .6, J)])

# ---------- le Ventoux : sommet blanc, tour, route des cyclistes
mont = "M0 218V160L10 155L22 152L34 146L46 142L56 136L64 130L72 126L80 119.5L87 116L95 113.5L101 114.5L107 118L113 123.5L119 128L127 136L136 141L145 147L154 150V218Z"
vent = P(mont, B)
vent += P("M95 113.5L101 114.5L107 118L113 123.5L119 128L127 136L136 141L145 147L154 150V172H122L112 152L104 135L98 124Z", R, 'class="mx" opacity=".5"')
vent += P("M72 126L80 119.5L87 116L95 113.5L101 114.5L107 118L113 123.5L108 125L104 123L101 128L96 124L92 129L86 125L81 129Z", C)
vent += P("M95 113.5L101 114.5L107 118L113 123.5L108 125L104 123L101 128L98 124Z", "url(#pB)")
vent += L("M86 125L82 133M92 129L90 137M101 128L103 137M108 125L113 134M78 131L70 139M66 134L58 143", C, .35, 'opacity=".55"')
vent += Q(93.5, 101, 2.7, 13, N) + Q(94.1, 105.5, 1.5, 8.6, C) + Q(94.1, 107, 1.5, 1.5, R) + Q(94.1, 110, 1.5, 1.5, R) + Q(94.5, 101.6, .7, 4, C) + Q(92.6, 112.4, 4.6, 1.6, C)
route = "M112 168C100 162 70 164 66 158C62 152 92 154 94 148.5C96 143 74 145 77 139.5C80 135 92 137 91 131.5"
vent += L(route, C, 1.5) + L(route, B, .25, 'stroke-dasharray="1 1"')
velo = L("M-1.5 0L-.4 -1.7L1 -1.7L1.6 0M-.4 -1.7L.3 0L1 -1.7", C, .28) + O(-1.5, 0, .85, "none", f'stroke="{C}" stroke-width=".3"') + O(1.6, 0, .85, "none", f'stroke="{C}" stroke-width=".3"')
def cycliste(x, y, f, r): return G(x, y, 1.15, velo + L("M-.5 -2.2L.5 -3.4L1.2 -2", f, .8) + O(.9, -4.1, .6, f), r)
vent += cycliste(77, 160.6, J, 8) + cycliste(84, 161.6, R, 6) + cycliste(84, 152.4, J, -3)
# pins et vignes
pin = P("M0 0L-1.7 0L-.7 -1.8L-1.3 -1.8L0 -4.4L1.3 -1.8L.7 -1.8L1.7 0Z", V)
for _ in range(46):
    x = random.uniform(98, 153); y = 151 + (abs(x-128)/13) + random.uniform(0, 9)
    vent += G(round(x, 1), round(y, 1), round(random.uniform(.6, .95), 2), pin)
for _ in range(20):
    x = random.uniform(1, 28); vent += G(round(x, 1), round(159 + random.uniform(0, 5), 1), round(random.uniform(.6, .9), 2), pin)

# ---------- collines : vignes à gauche, lavande à droite, aqueduc de Carpentras
col = P("M0 186V167Q24 161 52 165T104 170V186Z", J)
for k in range(15): col += L(f"M{-6+k*8} 186Q{12+k*5} 174 {24+k*3.2:.1f} 163.6", V, .9, 'stroke-dasharray=".1 1.7" clip-path="url(#cG)"')
col += P("M62 186Q92 167 122 165T154 163V186Z", "#5b6f9c")
for k in range(13): col += L(f"M{58+k*9} 186Q{84+k*6} 174 {104+k*4.4:.1f} 165", C, .7, 'stroke-dasharray=".1 1.5" opacity=".75" clip-path="url(#cD)"')
aq = Q(104, 158.5, 50, 2, C) + Q(104, 158.1, 50, .7, R)
x = 104
aqp = f"M104 160H154V176H104Z"
for k in range(7): aqp += f"M{x+1.3+k*7.3:.1f} 177V165.5a3 3 0 0 1 6 0V177Z"
aq += f'<path d="{aqp}" fill="{C}" fill-rule="evenodd"/><path d="{aqp}" fill="url(#pB)" fill-rule="evenodd" opacity=".5"/>'

# ---------- village
S = 183.5
def volets(x, y, f=B): return Q(x-.75, y, 1.5, 2.4, N) + Q(x-1.75, y-.1, .9, 2.6, f) + Q(x+.85, y-.1, .9, 2.6, f)
def maison(x, w, h, mur=C, vol=B, fen=2, fl=False, porte=True):
    m = P(f"M{x} {S+1}V{S-h}H{x+w}V{S+1}Z", mur) + P(f"M{x+w*.76:.1f} {S+1}V{S-h}H{x+w}V{S+1}Z", "url(#pB)", 'opacity=".75"')
    m += P(f"M{x-.8} {S-h+.2}L{x+1.6} {S-h-2.8}H{x+w-1.6}L{x+w+.8} {S-h+.2}Z", R)
    k = x + .6
    while k < x+w-.4: m += L(f"M{k:.1f} {S-h}V{S-h-2.2 if k > x+1.6 and k < x+w-1.6 else S-h-1}", N, .16, 'opacity=".55"'); k += 1.15
    for i in range(fen):
        fx = x + w*(i+1)/(fen+1); m += volets(fx, S-h+1.7, vol)
        if fl: m += Q(fx-1, S-h+4.2, 2, .5, R) + "".join(O(fx-.8+j*.55, S-h+4, .36, [R, J][j % 2]) for j in range(4))
    if porte: m += P(f"M{x+w/2-1.1:.1f} {S+1}V{S-2.6}a1.1 1.1 0 0 1 2.2 0V{S+1}Z", vol)
    return m
def cypres(x, h): return P(f"M{x} {S+1}Q{x-2.5} {S-5} {x} {S-h}Q{x+2.5} {S-5} {x} {S+1}Z", V) + L(f"M{x+.3} {S-2}Q{x+.9} {S-6} {x+.2} {S-h+4}", J, .25, 'opacity=".7"')
vil = maison(-4, 13, 9, fl=True) + maison(9, 11, 12.5, "#f7d58a", V, 2) + maison(20, 12, 9.5, C, R, 2, True)
px, pw, ph = 33.5, 35, 15
vil += maison(70, 11, 11, "#f7d58a", B, 2, True) + maison(81, 13, 8.5, C, V, 2) + maison(102, 12, 10, C, R, 2, True) + maison(114, 11, 13, "#f7d58a", B, 2) + maison(125, 13, 9, C, V, 2, True) + maison(138, 9, 12, "#f7d58a", R, 1) + maison(147, 11, 9, C, B, 1)
# clocher provençal à campanile
tx = 93.5
vil += Q(tx, S-21, 8.5, 22, C) + Q(tx+6, S-21, 2.5, 22, "url(#pB)", 'opacity=".75"') + Q(tx-.7, S-21.8, 9.9, 1.1, R) + P(f"M{tx+2.7} {S-14.2}V{S-17.8}a1.55 1.55 0 0 1 3.1 0V{S-14.2}Z", N) + P(f"M{tx+3.4} {S-15}q.85 -3.4 1.7 0Z", J)
vil += O(tx+4.25, S-10.6, 1.7, C, f'stroke="{B}" stroke-width=".45"') + L(f"M{tx+4.25} {S-11.7}V{S-10.6}H{tx+5.1}", B, .35)
vil += L(f"M{tx+1.4} {S-21.8}Q{tx+1.6} {S-26} {tx+4.25} {S-27.6}Q{tx+6.9} {S-26} {tx+7.1} {S-21.8}M{tx+2.9} {S-21.8}Q{tx+3.1} {S-25.5} {tx+4.25} {S-27.6}Q{tx+5.4} {S-25.5} {tx+5.6} {S-21.8}M{tx+1.5} {S-24}H{tx+7}M{tx+4.25} {S-27.6}V{S-30}M{tx+3.4} {S-29.2}H{tx+5.1}", C, .35) + O(tx+4.25, S-23.2, .8, J)
vil += cypres(8.5, 17) + cypres(70.4, 18) + cypres(82, 13) + cypres(125.4, 18) + cypres(147.4, 16)
# linge et chat
vil += L(f"M115 {S-7.4}Q120 {S-6.4} 125 {S-7.4}", N, .2) + "".join(Q(115.9+k*2.2, S-7, 1.5, 2+(k % 2)*.6, f) for k, f in enumerate([R, C, B, J]))
vil += G(27, S-12.3, .62, P("M-2.6 0C-3 -2.6 -1 -3.4 .6 -3.2L.5 -5.4L1.4 -4.6H2.4L3.3 -5.4L3.2 -2.6C3 -1.6 2.6 -1.4 2.5 0Z", N) + L("M-2.4 -.3C-4.6 -.4 -4.4 -2.8 -3.4 -3", N, .7) + O(1.5, -3.6, .25, J) + O(2.5, -3.6, .25, J))

# ---------- la pizzeria
z = P(f"M{px} {S+1}V{S-ph}H{px+pw}V{S+1}Z", C) + P(f"M{px+pw-5} {S+1}V{S-ph}H{px+pw}V{S+1}Z", "url(#pB)", 'opacity=".7"')
z = Q(px+7, S-ph-9.4, 4, 7, C) + Q(px+9.4, S-ph-9.4, 1.6, 7, "url(#pB)") + Q(px+6.4, S-ph-10.2, 5.2, 1.3, R) + z
z += P(f"M{px-1.2} {S-ph+.2}L{px+2.6} {S-ph-4.2}H{px+pw-2.6}L{px+pw+1.2} {S-ph+.2}Z", R)
for r in range(3):
    k = px + 1 + r*.6
    while k < px+pw-1-r*.5: z += L(f"M{k:.1f} {S-ph-.2-r*1.35:.1f}a.75 .7 0 0 1 1.5 0", N, .2, 'opacity=".6"'); k += 1.5
z += Q(px+2, S-ph+1.2, 29.5, 3.6, B, 'rx=".6"') + f'<text x="{px+16.75}" y="{S-ph+4.05}" font-family="BC" font-weight="800" font-size="3.1" letter-spacing=".7" text-anchor="middle" fill="{J}">CHEZ COCO</text>'
z += Q(px+2, S-8.4, 17.5, 8, J) + Q(px+2, S-8.4, 17.5, 8, "none", f'stroke="{B}" stroke-width=".6"')
z += P(f"M{px+3.5} {S-.8}V{S-3.6}a4 3.6 0 0 1 8 0V{S-.8}Z", R) + P(f"M{px+5.2} {S-.8}V{S-2.6}a2.3 2.2 0 0 1 4.6 0V{S-.8}Z", N) + P(f"M{px+6} {S-.8}q-.4 -1.6 .8 -2.6q.3 .8 .8 .4q.6 -.6 .5 -1.2q1.6 1.6 .8 3.4Z", J)
z += G(px+15.4, S-1, .92, P("M-1.9 .4C-2.2 -2 -1.6 -3 0 -3S2.2 -2 1.9 .4Z", C) + O(0, -4, 1.15, "#e8b48a") + P("M-1.3 -4.7C-2.6 -5.4 -1.8 -7 -.8 -6.5C-.4 -7.3 .7 -7.2 .9 -6.5C2.1 -6.9 2.5 -5.3 1.3 -4.7Z", C, f'stroke="{B}" stroke-width=".25"') + L("M-.6 -3.55Q-.2 -3.9 0 -3.55Q.2 -3.9 .6 -3.55", N, .35) + L("M-1.6 -2.2L-2.4 -4.4M1.6 -2.2L2.2 -4", C, .7))
z += P(f"M{px+21.4} {S+1}V{S-8.4}H{px+27.4}V{S+1}Z", B) + Q(px+22.3, S-7.4, 4.2, 3.6, J) + O(px+26.6, S-2.6, .35, J)
for k in range(12):
    x0 = px+1.2+k*2.3; z += P(f"M{x0:.1f} {S-ph+5.2}h2.3v2.3a1.15 1.15 0 0 1 -2.3 0Z", [R, C][k % 2]) + (L(f"M{x0:.1f} {S-ph+5.2}h2.3", R, .3))
z += Q(px+28.6, S-5.6, 3.6, 5.4, N, 'rx=".3"') + L(f"M{px+29.3} {S-4.4}h2.2M{px+29.3} {S-3.3}h1.6M{px+29.3} {S-2.2}h2", C, .3)
fum = f"M{px+9} {S-ph-10.8}C{px+15} {S-ph-15} {px+3} {S-ph-19} {px+10} {S-ph-25}"
z += L(fum, C, 1.7, 'opacity=".9"') + L(f"M{px+12.4} {S-ph-13}C{px+17} {S-ph-17} {px+9} {S-ph-20} {px+14} {S-ph-26}", C, .7, 'opacity=".7"')

# ---------- la place : terrasse, scooter, chien, platane, guirlande
sol = P(f"M0 {S+.6}H{W}V{S+6.4}H0Z", "#ecd9ae")
for k in range(70):
    sol += L(f"M{random.uniform(0,152):.1f} {S+random.uniform(1.6,5.8):.1f}h{random.uniform(.8,2):.1f}", B, .18, 'opacity=".35"')
def table(x, f):
    par = P(f"M{x-4.6} {S-6.2}Q{x} {S-11.4} {x+4.6} {S-6.2}Z", f) + "".join(P(f"M{x-4.6+k*2.3:.2f} {S-6.2}q1.15 1 2.3 0Z", f) for k in range(4)) + L(f"M{x} {S-10}Q{x-1.4} {S-8} {x-1.6} {S-6.2}M{x} {S-10}Q{x+1.4} {S-8} {x+1.6} {S-6.2}", C, .4)
    t = L(f"M{x} {S-6}V{S+4}", N, .5) + Q(x-2.7, S-.2, 5.4, .8, R) + "".join(Q(x-2.7+k*1.35, S+.6, .68, .9, R) + Q(x-2.02+k*1.35, S+.6, .68, .9, C) for k in range(4))
    t += f'<ellipse cx="{x-.9}" cy="{S-.4}" rx="1.4" ry=".4" fill="{J}"/>' + Q(x+1.1, S-1.8, .6, 1.6, V)
    for d, cc in ((-1, B), (1, R)):
        t += O(x+d*4, S-2.7, .85, "#e8b48a") + P(f"M{x+d*4-1} {S+1.4}V{S-.8}a1 1 0 0 1 2 0V{S+1.4}Z", cc) + L(f"M{x+d*4-1} {S+1.5}h2M{x+d*4-.8} {S+1.5}V{S+4}M{x+d*4+.8} {S+1.5}V{S+4}", N, .4) + P(f"M{x+d*4-.9} {S-2.8}a.9 .9 0 0 1 1.8 0Z", N)
    return t + par
pl = table(12, J) + table(25, R)
# scooter de livraison
pl += G(84, S+3.4, 1.05, O(-3.4, 0, 1.4, N) + O(-3.4, 0, .55, C) + O(3.6, 0, 1.4, N) + O(3.6, 0, .55, C) + P("M-5 -1.5C-4.8 -3.4 -1.6 -3.6 -1.2 -1.6H1.4L2.6 -5.6H3.4L4.4 -1.4L2 -.4H-2Z", R) + L("M2.8 -5.6L2.2 -6.6H1.2", N, .5) + Q(-5.4, -6.8, 3.6, 3.2, J) + f'<text x="-3.6" y="-4.6" font-family="BC" font-weight="800" font-size="1.7" text-anchor="middle" fill="{R}">COCO</text>' + P("M-1.8 -3.2C-1.6 -6 .4 -6.4 .8 -5L1.9 -5.4L2 -4.8L.6 -4C.6 -3 1.6 -2.8 1.2 -1.6L.4 -1.6L-.2 -2.8Z", B) + O(.4, -7, 1.15, J) + P("M.6 -7.3H1.6V-6.6H.6Z", N) + L("M-7 -1.4H-9.6M-6.6 -3H-8.6M-7.2 .2H-8.8", B, .35))
# chien, fontaine, promeneurs
pl += G(75.2, S+4.2, .72, P("M-3 0V-2.6L-3.8 -4L-2.6 -3.2H1.4L2 -4.8L3 -4.4L4 -3.6L2.6 -2.8V0H1.8V-1.6H-2.2V0Z", N))
pl += G(113, S+4, 1, P("M-4.4 0V-2H4.4V0Z", C, f'stroke="{B}" stroke-width=".3"') + Q(-.7, -6.4, 1.4, 4.4, C, f'stroke="{B}" stroke-width=".3"') + O(0, -6.8, 1, R) + L("M-.6 -5.4Q-2.6 -5.6 -2.8 -2.4M.6 -5.4Q2.6 -5.6 2.8 -2.4", B, .4) + L("M-3.6 -2H3.6", B, .6))
def gens(x, f, j, s=1): return G(x, S+4.6, s, O(0, -6, .95, "#e8b48a") + P("M-1 -6.1a1 1 0 0 1 2 0Z", N) + P("M-1.2 -2V-4.2a1.2 1 0 0 1 2.4 0V-2Z", f) + L("M-.5 -2V0M.5 -2V0", j, .7))
pl += gens(125, R, B) + gens(128.4, J, N, .92) + gens(130.8, B, R, .62)
# platane
pl += L(f"M142 {S+4.6}V{S-4}M142 {S-1}L139.4 {S-4.6}M142 {S-2}L145 {S-5}", "#7b4a2b", 1.1) + "".join(O(x, y, r, V) for x, y, r in [(138.6, S-6.4, 3), (142.4, S-8.6, 3.6), (146, S-6, 3)]) + "".join(O(136.5+random.uniform(0, 11), S-11+random.uniform(0, 7), .38, J) for _ in range(16))
# guirlande entre la pizzeria et le clocher
g = ""
for k in range(9):
    t = k/8; gx = px+pw+t*(tx-px-pw); gy = S-14.6+math.sin(math.pi*t)*3.2
    g += O(gx, gy+.9, .55, [J, R, C][k % 3])
pl += L(f"M{px+pw} {S-14.6}Q{(px+pw+tx)/2} {S-8.2} {tx} {S-14.6}", N, .25) + g
ois = "".join(L(f"M{x} {y}q1.2 -1.5 2.2 0q1.2 -1.5 2.2 0", B, .45) for x, y in [(8, 57), (13, 60.5), (140, 56.5), (18, 137), (134, 131)])

# ---------- nappe à carreaux en bas
nap = Q(0, 210, W, 6, C)
for i in range(52):
    for j in range(2): nap += Q(i*3, 210+j*3, 3, 3, R, f'opacity="{.95 if (i+j) % 2 == 0 else .28}"')

if PHOTO:
    pizza = O(cx, cy, Rp+2.6, J) + O(cx, cy, Rp+2.6, "url(#pR)", 'opacity=".55"') + f'<ellipse cx="{cx+.6}" cy="{cy+.9}" rx="{Rp-.3}" ry="{Rp-.3}" fill="{N}" opacity=".35"/><image href="{PHOTO}" x="{cx-Rp}" y="{cy-Rp}" width="{2*Rp}" height="{2*Rp}" transform="rotate(-95 {cx} {cy})"/>'
else: pizza = O(cx, cy, Rp, J) + f'<circle cx="{cx}" cy="{cy}" r="{Rp-3}" fill="none" stroke="{R}" stroke-width="6"/>'
def trame(i, pas, r, f): return f'<pattern id="{i}" width="{pas}" height="{pas}" patternUnits="userSpaceOnUse" patternTransform="rotate(18)"><circle cx="{pas/2}" cy="{pas/2}" r="{r}" fill="{f}"/></pattern>'
html = f'''<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>Chez Coco</title><style>
@font-face{{font-family:Fr;src:url("file://{F}/fraunces-latin-700-normal.woff2");font-weight:700}}
@font-face{{font-family:BC;src:url("file://{F}/barlow-condensed-latin-800-normal.woff2");font-weight:800}}
@font-face{{font-family:WS;src:url("file://{F}/work-sans-latin-600-normal.woff2");font-weight:600}}
@page{{size:154mm 216mm;margin:0}}*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:154mm;height:216mm}}
.page{{width:154mm;height:216mm;position:relative;overflow:hidden;background:{C}}}
svg.art{{position:absolute;inset:0;width:154mm;height:216mm}}.mx{{mix-blend-mode:multiply}}
.t{{position:absolute;left:0;width:154mm;text-align:center;white-space:nowrap}}
.titre{{top:8.4mm;font:700 70pt/1 Fr;color:{R};letter-spacing:-.5pt;transform:translate(.9mm,.8mm)}}.titre.o{{color:{B};transform:none}}
.sous{{top:36.3mm;font:800 15pt/1 BC;letter-spacing:2.4pt;text-transform:uppercase;color:{B}}}
.b1{{top:{S+5.2}mm;font:800 17pt/1 BC;letter-spacing:1.6pt;text-transform:uppercase;color:{C}}}
.b2{{top:{S+12.4}mm;font:600 14pt/1 WS;color:{C}}}.b3{{top:{S+18.4}mm;font:600 18pt/1 WS;color:{J}}}
.b4{{left:auto;right:9mm;width:auto;top:{S+20.6}mm;font:600 5.5pt/1.25 WS;color:{C};text-align:right}}.b5{{right:auto;left:9mm;text-align:left}}
</style></head><body><div class="page"><svg class="art" viewBox="0 0 154 216" xmlns="http://www.w3.org/2000/svg"><defs>
{trame("pB", 1.2, .32, B)}{trame("pR", 1.6, .5, R)}
<clipPath id="cG"><path d="M0 186V167.6Q24 161.6 52 165.6T104 170.6V186Z"/></clipPath><clipPath id="cD"><path d="M62 186Q92 167.6 122 165.6T154 163.6V186Z"/></clipPath></defs>
<g transform="translate(0 -3.5)">{rays}{ois}{volant}{pizza}{vent}{aq}{col}{vil}{z}{sol}{pl}<rect x="0" y="{S+6.2}" width="154" height="34" fill="{B}"/></g>{nap}</svg>
<div class="t titre">Chez Coco</div><div class="t titre o">Chez Coco</div><div class="t sous">La pizza se lève sur le Ventoux</div>
<div class="t b1">Pizzeria · Carpentras</div><div class="t b2">Ouverture : date à compléter</div><div class="t b3">Tél. : à compléter</div><div class="t b4">Commerce imaginaire,<br>exemple</div><div class="t b4 b5">Photo pizza : Bex Walton,<br>CC BY 2.0, modifiée</div>
</div></body></html>'''
open("flyer.html", "w").write(html)
