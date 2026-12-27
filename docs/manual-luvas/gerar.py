"""Gera manual.html. Depois: imprimir em PDF pelo Chrome (veja o fim do arquivo)."""
from pathlib import Path
C = dict(bat="#d62828", v3="#f28c1b", gnd="#222", sda="#1d6fd8", scl="#c9a400", ind="#8a3ffc",
         med="#12924f", ane="#e0469a", mot="#7a4a21")
FAD = "#cfcfcf"

def t(x, y, s, size=13, a="middle", w=400, c="#111", extra=""):
    return f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{a}" font-weight="{w}" fill="{c}" {extra}>{s}</text>'
def rect(x, y, w, h, r=4, f="#fff", s="#111", sw=2):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" stroke="{s}" stroke-width="{sw}"/>'
def circ(x, y, r, f="#fff", s="#111", sw=2):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" stroke="{s}" stroke-width="{sw}"/>'
def line(x1, y1, x2, y2, c="#111", w=2):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>'
def wire(pts, c, on=True):
    p = " ".join(f"{x},{y}" for x, y in pts); col = c if on else FAD; w = 5 if on else 3
    base = f'fill="none" stroke-linejoin="round" stroke-linecap="round" points="{p}"'
    return f'<polyline {base} stroke="#fff" stroke-width="{w+5}"/><polyline {base} stroke="{col}" stroke-width="{w}"/>'
def svg(w, h, body, cls=""):
    return f'<svg class="{cls}" viewBox="0 0 {w} {h}" role="img">{body}</svg>'
def g(body, x=0, y=0, s=1, op=1, rot=0):
    return f'<g transform="translate({x} {y}) scale({s}) rotate({rot})" opacity="{op}">{body}</g>'

LEFT = ["5", "6", "7", "8", "9", "10", "20", "21"]
RIGHT = ["5V", "G", "3.3", "4", "3", "2", "1", "0"]
def board(hl=None):
    """Placa 130x240, USB para cima. Pinos em x=10 e x=120, y=40+24i."""
    hl = hl or {}
    b = rect(0, 0, 130, 240, 6, "#22314a") + rect(38, -16, 54, 50, 6, "#ddd") + t(65, 14, "USB-C", 11)
    b += rect(32, 62, 22, 18, 3, "#ddd") + rect(76, 62, 22, 18, 3, "#ddd") + t(43, 93, "BOOT", 8, c="#fff") + t(83, 93, "RST", 8, c="#fff")
    b += f'<rect x="47" y="112" width="36" height="36" fill="#555" stroke="#111" transform="rotate(45 65 130)"/>'
    b += rect(47, 214, 36, 14, 2, "#d62828") + t(65, 200, "antena", 9, c="#fff")
    for i, (l, r) in enumerate(zip(LEFT, RIGHT)):
        y = 40 + 24 * i
        for x, n, lx in ((10, l, 27), (120, r, 103)):
            b += circ(x, y, 6, hl.get(n, "#f4d58d"), "#111", 1.5) + t(lx, y + 4, n, 10.5, w=700, c="#fff")
    return b
MP = ["INT", "AD0", "XCL", "XDA", "SDA", "SCL", "GND", "VCC"]
def mpu():
    """110x180; pinos em x=100, y=20+20i (VCC embaixo)."""
    b = rect(0, 0, 110, 180, 5, "#1b5fa8") + circ(16, 18, 8) + circ(16, 162, 8) + rect(22, 74, 32, 32, 2, "#222")
    b += t(38, 125, "MPU", 10, c="#fff", w=700) + t(38, 137, "6050", 10, c="#fff", w=700)
    for i, n in enumerate(MP):
        b += circ(100, 20 + 20 * i, 5.5, "#f4d58d", "#111", 1.5) + t(90, 24 + 20 * i, n, 10, "end", 700, "#fff")
    return b
def transistor():
    """Face plana para frente. Pernas E B C em x=-22,0,22, y=60."""
    b = line(-8, 26, -22, 60, "#888", 4) + line(0, 26, 0, 60, "#888", 4) + line(8, 26, 22, 60, "#888", 4)
    b += '<path d="M-22 28 V-8 Q-22 -16 -14 -16 H14 Q22 -16 22 -8 V28 Z" fill="#333" stroke="#111" stroke-width="2"/>' + t(0, 8, "2N", 10, c="#fff") + t(0, 19, "2222", 10, c="#fff")
    return b
def motor(): return circ(0, 0, 26, "#ddd") + circ(0, 0, 5, "#999") + '<path d="M-14 -10 A17 17 0 0 1 14 -10" fill="none" stroke="#111" stroke-width="2"/>'
def resistor(v=False):
    b = line(-30, 0, 30, 0, "#888", 3) + rect(-17, -7, 34, 14, 6, "#ecd2a0") + "".join(rect(x, -7, 3, 14, 0, c, c, 0) for x, c in ((-11, "#d62828"), (-5, "#d62828"), (1, "#7a4a21"), (9, "#c9a400")))
    return f'<g transform="rotate(90)">{b}</g>' if v else b
def diode(): return line(-25, 0, 25, 0, "#888", 3) + rect(-13, -6, 26, 12, 3, "#f4a261") + rect(5, -6, 5, 12, 0, "#111")
def ball(c): return circ(0, 0, 32, c + "33", "#111") + f'<path d="M-9 14 V-2 A9 9 0 0 1 9 -2 V14 Z" fill="{c}" stroke="#111" stroke-width="2"/>' + line(-5, 14, -5, 40, "#888", 3) + line(5, 14, 5, 33, "#888", 3)
def battery():
    b = rect(0, 0, 150, 72, 6, "#333")
    for i in range(3):
        y = 7 + 21 * i; b += rect(12, y, 118, 16, 4, "#f2c230") + rect(130, y + 4, 6, 8, 1, "#ccc") + t(70, y + 12, "AAA 1,5 V", 10)
    return b
def switch(): return rect(-20, -14, 40, 28, 4, "#333") + '<path d="M-13 -8 H13 V8 H-13 Z" fill="#666" stroke="#111"/>' + t(-6, 4, "I", 11, c="#fff") + t(7, 4, "O", 11, c="#fff")
def pad(c, n): return circ(0, 0, 17, c) + '<path d="M-10 -5 H10 M-10 0 H10 M-10 5 H10" stroke="#fff" stroke-width="1.6" stroke-dasharray="4 2"/>' + t(26, 4, n, 13, "start", 700)

GREEN, RED = "#2fbf4a", "#e02b2b"
def wiring(on=None):
    al = {"sensor", "dedos", "motor", "led", "energia"}; on = al if on is None else on
    o = lambda k: k in on
    pl = lambda i: (325, 220 + 24 * i); pr = lambda i: (435, 220 + 24 * i)
    any3 = o("sensor") or o("motor") or o("led"); anyg = any3 or o("dedos")
    b = wire([(40, 560), (720, 560)], C["v3"], any3) + wire([(40, 592), (720, 592)], C["gnd"], anyg)
    b += wire([pr(2), (462, 268), (462, 560)], C["v3"], any3) + wire([pr(1), (482, 244), (482, 592)], C["gnd"], anyg)
    # sensor (pinos em x=150)
    m = lambda n: (150, 200 + 20 * MP.index(n))
    b += wire([m("SDA"), (290, 280), (290, 244), pl(1)], C["sda"], o("sensor")) + wire([m("SCL"), (303, 300), (303, 268), pl(2)], C["scl"], o("sensor"))
    b += wire([m("GND"), (184, 320), (184, 592)], C["gnd"], o("sensor")) + wire([m("VCC"), (168, 340), (168, 560)], C["v3"], o("sensor"))
    # motor
    M = o("motor")
    b += wire([(68, 500), (68, 592)], C["gnd"], M) + wire([(112, 500), (225, 500), (225, 440)], C["mot"], M)
    b += wire([(90, 500), (90, 528), (310, 528), (310, 340), pl(5)], C["ind"] if False else "#0aa5a5", M)
    b += wire([(275, 440), (275, 560)], C["v3"], M)
    # dedos
    D = o("dedos")
    for i, y, c in ((3, 262, "ind"), (4, 312, "med"), (6, 364, "ane")):
        x = {3: 520, 4: 536, 6: 552}[i]
        b += wire([pr(i), (x, pr(i)[1]), (x, y), (600, y)], C[c], D)
    b += wire([(600, 416), (572, 416), (572, 592)], C["gnd"], D)
    # led
    b += wire([(645, 560), (645, 538)], C["v3"], o("led")) + wire([(655, 505), (685, 505), (685, 592)], C["gnd"], o("led"))
    # energia
    E_ = o("energia")
    b += wire([(560, 90), (500, 90)], C["bat"], E_) + wire([(460, 90), (450, 90), (450, 220), pr(0)], C["bat"], E_) + wire([(560, 120), (520, 120), (520, 180), (482, 180), (482, 244)], C["gnd"], E_)
    dot = lambda x, y, c, k: circ(x, y, 6, c if k else FAD, c if k else FAD, 1)
    for x, k in ((168, "sensor"), (275, "motor"), (645, "led")): b += dot(x, 560, C["v3"], o(k))
    b += dot(462, 560, C["v3"], any3) + dot(482, 592, C["gnd"], anyg)
    for x, k in ((184, "sensor"), (68, "motor"), (572, "dedos"), (685, "led")): b += dot(x, 592, C["gnd"], o(k))
    b += dot(482, 244, C["gnd"], anyg or E_)
    # componentes
    op = lambda k: 1 if o(k) else .28
    hl = {}
    if any3: hl["3.3"] = C["v3"]
    if anyg or E_: hl["G"] = "#777"
    if E_: hl["5V"] = C["bat"]
    if o("sensor"): hl.update({"6": C["sda"], "7": C["scl"]})
    if D: hl.update({"4": C["ind"], "3": C["med"], "1": C["ane"]})
    if M: hl["10"] = "#0aa5a5"
    b += g(board(hl), 315, 180) + g(mpu(), 50, 180, op=op("sensor"))
    b += g(transistor(), 90, 440, op=op("motor")) + g(motor(), 250, 405, op=op("motor")) + g(line(235, 425, 225, 446, "#888", 3) + line(265, 425, 275, 446, "#888", 3), op=op("motor"))
    b += g(diode(), 250, 468, op=op("motor")) + g(resistor(), 240, 528, op=op("motor"))
    b += g(t(58, 496, "E", 12, "end", 700) + t(103, 516, "B", 12, w=700) + t(122, 494, "C", 12, w=700) + t(250, 372, "motor", 12, w=700) + t(240, 549, "220 Ω", 11), op=op("motor"))
    for y, c, n in ((262, "ind", "indicador"), (312, "med", "médio"), (364, "ane", "anelar"), (416, "gnd", "polegar")):
        b += g(pad(C[c], n), 617, y, op=op("dedos"))
    b += g(ball(GREEN), 650, 472, op=op("led")) + g(resistor(True), 645, 532, .7, op("led")) + g(t(634, 537, "220 Ω", 11, "end"), op=op("led"))
    b += g(battery(), 560, 70, op=op("energia")) + g(switch(), 480, 90, op=op("energia")) + g(t(480, 66, "chave", 12, w=700) + t(548, 84, "+", 16, w=700) + t(548, 136, "−", 16, w=700), op=op("energia"))
    b += t(728, 564, "3.3", 12, "start", 700, C["v3"] if any3 else FAD) + t(728, 596, "G", 12, "start", 700, "#111" if anyg else FAD)
    return svg(760, 620, b, "wiring")

def hand(back=True, body=""):
    """Mão ESQUERDA 400x470. Costas: polegar à direita. Palma: espelhada."""
    F = [((140, 260), (120, 142), 38), ((178, 240), (168, 86), 42), ((218, 236), (220, 62), 42), ((258, 242), (274, 92), 42), ((255, 350), (356, 238), 46)]
    d = ""
    for ex, col in ((5, "#111"), (0, "#f3efe6")):
        d += f'<rect x="{119-ex/2}" y="{225-ex/2}" width="{162+ex}" height="{190+ex}" rx="38" fill="{col}"/>'
        d += f'<rect x="{126-ex/2}" y="{385-ex/2}" width="{148+ex}" height="{75+ex}" rx="8" fill="{col}"/>'
        for a, c, w in F: d += line(*a, *c, col, w + ex)
    d += line(126, 404, 274, 404, "#999", 2)
    if not back: d = f'<g transform="translate(400 0) scale(-1 1)">{d}</g>'
    return d + body
def call(x1, y1, x2, y2, n):
    return line(x1, y1, x2, y2, "#111", 1.5) + circ(x1, y1, 3, "#111") + circ(x2, y2, 14, "#ffdb00") + t(x2, y2 + 5, n, 14, w=700)
def back_parts(c=GREEN, which="ABCDE"):
    b = ""
    if "D" in which: b += g(battery(), 141, 408, .78)
    if "C" in which: b += g(board(), 224, 398, .36, rot=180)
    if "B" in which: b += g(mpu(), 238, 250, .42, rot=90)
    if "A" in which: b += g(circ(0, 0, 24, c + "66"), 216, 224)
    if "E" in which: b += g(motor(), 272, 108, .55)
    return b
def wires_back():
    W = lambda p, c: f'<path d="{p}" fill="none" stroke="{c}" stroke-width="3" stroke-dasharray="7 4"/>'
    return W("M190 340 C150 300 172 200 168 110", C["ane"]) + W("M205 330 C250 250 222 180 220 90", C["med"]) + W("M212 330 C262 270 262 190 268 125", C["ind"]) + W("M220 345 C270 340 310 300 352 246", "#222")
def tip(x, y, c): return g(circ(0, 0, 14, c) + '<path d="M-8 -4 H8 M-8 0 H8 M-8 4 H8" stroke="#fff" stroke-width="1.5" stroke-dasharray="3 2"/>', x, y)
PALM = [(180, 64, C["med"], "médio"), (126, 94, C["ind"], "indicador"), (232, 88, C["ane"], "anelar"), (44, 238, "#222", "polegar")]
def palm(): return hand(False, "".join(tip(x, y, c) for x, y, c, _ in PALM))

# ---------- peças ----------
S = "https://www.saravati.com.br/"
PARTS = [  # letra, nome, qtd por luva, desenho, qtd compra, unitário, loja, link
 ("A", "Placa ESP32-C3 Super Mini", "1", g(board(), 38, 22, .42), 2, 27.40, "Piscaled", "https://www.piscaled.com.br/placa-super-mini-esp32-c3-wi-fi-e-ble"),
 ("B", "Sensor MPU-6050 (GY-521)", "1", g(mpu(), 38, 24, .5), 2, 29.90, "Saravati", S + "modulo-acelerometro-e-giroscopio-3-eixos-mpu-6050-gy-521.html"),
 ("C", "Motor de vibração 1027", "1", g(motor(), 65, 60, 1.1), 2, 5.50, "Saravati", S + "motor-de-vibracao-1027.html"),
 ("D", "Transistor 2N2222", "1", g(transistor(), 65, 42), 3, .60, "Saravati", S + "transistor-npn-2n2222-to-92.html"),
 ("E", "Diodo 1N4148", "1", g(diode(), 65, 62, 1.6), 3, .12, "Saravati", S + "diodo-1n4148-do-35-de-vidro.html"),
 ("F", "Resistor 220 Ω", "2", g(resistor(), 65, 46, 1.4) + g(resistor(), 65, 80, 1.4), 6, .12, "Saravati", S + "resistor-220r-5-1-4w.html"),
 ("G", "LED verde (luva esquerda)", "1", g(ball(GREEN), 65, 50), 2, .20, "Saravati", S + "led-difuso-5mm-verde.html"),
 ("H", "LED vermelho (luva direita)", "–", g(ball(RED), 65, 50), 2, .10, "Saravati", S + "led-difuso-leitoso-5mm-vermelho.html"),
 ("I", "Suporte para 3 pilhas AAA", "1", g(battery(), 5, 30, .8), 2, 5.90, "Saravati", S + "suporte-pilhas-3-pilhas-aaa-com-pinos-pcb-preto.html"),
 ("J", "Mini chave liga/desliga", "1", g(switch(), 65, 60, 1.5), 2, 2.00, "Saravati", S + "mini-chave-gangorra-kcd11-101-2-terminais-preta.html"),
 ("K", "Linha condutiva, 1 m", "1", g(rect(-18, -30, 36, 60, 3, "#bbb") + "".join(line(-18, y, 18, y + 5, "#666", 1.5) for y in range(-24, 24, 6)), 65, 60), 2, 6.90, "Saravati", S + "linha-de-costura-condutiva-wearable-lilypad-1m.html"),
 ("L", "Cabo flexível 26 AWG, metro", "2,5 m", g("".join(circ(0, 0, r, "none", "#777", 4) for r in (18, 25, 32)), 65, 60), 5, 1.20, "Saravati", S + "cabo-flexivel-26-awg-0-14mm-cinza-vendido-p-metro.html"),
 ("M", "Tubo termorretrátil 2,5 mm", "½", g("".join(rect(-34, y, 68, 12, 6, "#333") for y in (-26, -6, 14)), 65, 60), 1, 1.90, "Saravati", S + "tubo-termo-retratil-espaguete-2-5mm-preto.html"),
 ("N", "Protoboard 170 pontos (teste)", "2", g(rect(-45, -34, 90, 68, 4, "#fff") + "".join(circ(-36 + 9 * i, y, 1.6, "#333") for i in range(9) for y in (-24, -16, -8, 8, 16, 24)), 65, 60), 2, 8.80, "Saravati", S + "protoboard-170-pontos.html"),
 ("O", "Cabos jumper macho/macho (teste)", "1 kit", g("".join(f'<path d="M-40 {y} C-10 {y-22} 10 {y+22} 40 {y}" fill="none" stroke="{c}" stroke-width="4"/>' for y, c in ((-18, "#d62828"), (0, "#1d6fd8"), (18, "#222"))), 65, 60), 1, 9.90, "Saravati", S + "cabos-jumper-premium-macho-macho-20cm-40-vias.html"),
 ("P", "Estanho para solda, 1,2 m", "½", g("".join(circ(0, 0, r, "none", "#999", 3) for r in (10, 16, 22, 28)), 65, 60), 1, 7.50, "Saravati", S + "estanho-de-solda-1-0mm-cartela-1-2m-solda-cobix.html"),
]
brl = lambda v: f"R$ {v:.2f}".replace(".", ",")
def pcard(p): return f'<div class="part"><b class="tag">{p[0]}</b>{svg(130, 125, p[3])}<div class="pn">{p[1]}</div><div class="pq">{p[2]}{"×" if p[2].isdigit() else ""}</div></div>'
def shop():
    r = ""; tot = {}
    for p in PARTS:
        s = p[4] * p[5]; tot[p[6]] = tot.get(p[6], 0) + s
        r += f'<tr><td><b class="tag">{p[0]}</b></td><td>{p[1]}</td><td class="n">{p[4]}</td><td class="n">{brl(p[5])}</td><td class="n">{brl(s)}</td><td><a href="{p[7]}">{p[6]}</a></td></tr>'
    foot = "".join(f'<tr class="tot"><td colspan="4">Total {k}</td><td class="n">{brl(v)}</td><td></td></tr>' for k, v in tot.items())
    foot += f'<tr class="tot big"><td colspan="4">Total sem frete, para as duas luvas</td><td class="n">{brl(sum(tot.values()))}</td><td></td></tr>'
    return f'<table><thead><tr><th></th><th>Peça</th><th class="n">Qtd.</th><th class="n">Unidade</th><th class="n">Total</th><th>Comprar</th></tr></thead><tbody>{r}{foot}</tbody></table>'

pages = []
def page(title, body, n=None):
    head = f'<div class="step"><span class="num">{n}</span><h2>{title}</h2></div>' if n else (f"<h2>{title}</h2>" if title else "")
    pages.append(f'<section>{head}{body}<footer>{len(pages)+1}</footer></section>')
def conn(rows): return '<table class="conn"><tbody>' + "".join(f'<tr><td><i style="background:{c}"></i>{a}</td><td>→</td><td>{b}</td></tr>' for a, b, c in rows) + "</tbody></table>"
ok = lambda s: f'<p class="ok"><b>Pronto quando:</b> {s}</p>'
warn = lambda s: f'<p class="warn"><b>Atenção:</b> {s}</p>'

page("", f'<div class="cover"><h1>LUVA</h1><p class="sub">Controle de holograma. Manual de montagem, par completo.</p>{svg(400, 470, hand(True, wires_back() + back_parts()))}<p>Todos os desenhos mostram a luva <b>esquerda</b>. A direita é igual, com três mudanças na etapa 9.</p></div>')
page("Antes de começar", f'''<div class="two"><div><h3>Você já deve ter em casa</h3><ul><li>Par de luvas finas e justas</li><li>2 bolinhas de pingue-pongue brancas</li><li>6 pilhas AAA alcalinas</li><li>Velcro ou elástico para o pulso</li><li>Agulha, linha comum e fita isolante</li><li>Cabo USB-C <b>de dados</b> (os que só carregam não servem)</li></ul></div>
<div><h3>Ferramentas</h3><ul><li>Ferro de solda de 30 a 40 W</li><li>Multímetro</li><li>Alicate de corte ou tesoura</li><li>Óculos de proteção</li></ul></div></div>
<h3>Quatro regras</h3><ol class="rules"><li><b>USB ou pilhas, nunca os dois.</b> Desligue a chave antes de conectar o cabo USB.</li><li><b>Mexeu em fio, tire a energia.</b> Nada de encaixar peças com a placa ligada.</li><li><b>Confira o nome impresso na placa</b>, não só a posição. Outro fabricante pode trocar a ordem dos pinos.</li><li><b>Solde longe da mão.</b> Nunca solde nem teste um conserto com a luva vestida.</li></ol>
<h3>A ordem que evita dor de cabeça</h3><p>Monte tudo primeiro na protoboard, etapas 1 a 6. Nessa fase você só solda as barras de pinos da placa e do sensor e os fios das pilhas. Só passe para a luva quando cada etapa funcionar. Faça a luva esquerda inteira antes de começar a direita.</p>
<h3>Programa de teste</h3><p>As etapas usam o arquivo <code>teste-luva/teste-luva.ino</code>, que está na mesma pasta deste manual.</p>''')
page("Peças", '<p>Quantidade para <b>uma</b> luva. As letras são as mesmas da lista de compras.</p><div class="parts">' + "".join(map(pcard, PARTS)) + "</div>")
bk = hand(True, wires_back() + back_parts() + call(216, 214, 60, 200, "1") + call(200, 262, 60, 262, "2") + call(180, 345, 60, 330, "3") + call(148, 436, 60, 430, "4") + call(272, 108, 350, 90, "5"))
page("Onde fica cada peça", f'<div class="two"><div><h3>Costas da mão</h3>{svg(400, 470, bk)}</div><div><h3>Palma</h3>{svg(400, 470, palm() + "".join(t({"indicador": 68, "anelar": 262}.get(n, x), {"indicador": 78, "anelar": 62, "médio": 32}.get(n, y - 34), n, 13, w=700) for x, y, _, n in PALM))}</div></div>'
 '<ol class="legend"><li><b>Bolinha com LED</b>, sobre os nós dos dedos. É ela que a webcam segue.</li><li><b>Sensor</b> bem firme no centro. Se balançar, a rotação sai errada.</li><li><b>Placa</b>, com o USB-C virado para o pulso, para alcançar o cabo.</li><li><b>Pilhas e chave</b> no pulso, presas com velcro.</li><li><b>Motor</b> no dorso da ponta do indicador.</li></ol><p>As almofadas coloridas na palma são feitas com a linha condutiva. Encostar um dedo no polegar fecha o contato, como um botão.</p>')
page("Mapa da placa", f'<div class="two mid"><div>{svg(300, 330, g(board({"5V":C["bat"],"G":"#777","3.3":C["v3"],"6":C["sda"],"7":C["scl"],"10":"#0aa5a5","4":C["ind"],"3":C["med"],"1":C["ane"]}), 55, 40, 1.15))}<p class="cap">Vista de cima: USB-C para cima, botões visíveis.</p></div><div>' + conn([("5V", "chave → pilha +", C["bat"]), ("G", "todos os GND", "#222"), ("3.3", "sensor, motor e LED", C["v3"]), ("6", "SDA do sensor", C["sda"]), ("7", "SCL do sensor", C["scl"]), ("10", "motor (via resistor)", "#0aa5a5"), ("4", "indicador", C["ind"]), ("3", "médio", C["med"]), ("1", "anelar", C["ane"])]) + '</div></div>'
 + warn("não use os pinos <b>2, 8 e 9</b>. Eles decidem como a placa liga, e um fio ali pode impedir que ela inicie.") + "<p>Vista por baixo, a ordem dos lados se inverte. Na dúvida, procure o <b>5V</b>: ele fica no canto ao lado do USB-C, e os vizinhos são G e 3.3.</p>")
page("Todas as ligações", f'<p>Este é o mapa completo. Nas próximas páginas, cada etapa acende só o que você liga naquele momento.</p>{wiring()}<p>As duas linhas de baixo são <b>emendas</b>: todos os fios laranja se juntam no pino 3.3, e todos os pretos no pino G. Onde os fios só se cruzam no desenho, eles <b>não</b> se encostam. Só há ligação onde existe uma <b>bolinha</b>.</p><h3>Como fazer as emendas na protoboard</h3><ol><li>Encaixe a placa em uma protoboard e deixe a outra livre.</li><li>Leve um jumper do pino <b>3.3</b> até uma coluna vazia da segunda protoboard. Os 5 furos dessa coluna agora são 3.3.</li><li>Faça o mesmo com o <b>G</b>, em outra coluna. Se faltar furo, ligue essa coluna a mais uma.</li><li>Ligue ali todos os fios laranja e pretos do desenho.</li></ol><p>Na luva, a emenda é igual: torça os fios juntos, solde e cubra com tubo.</p>')
page("Ligar a placa", f'''<div class="two mid"><div>{svg(300, 320, g(board(), 85, 60) + rect(130, 0, 40, 40, 4, "#444") + line(150, -5, 150, 5, "#444", 14))}</div><div><ol><li>Solde as duas barras de pinos que vêm com a placa e encaixe-a na protoboard, com uma fileira de cada lado do vão central.</li><li>Instale a <b>Arduino IDE</b> e, no Gerenciador de Placas, o pacote <b>esp32</b> da Espressif.</li><li>Escolha a placa <b>ESP32C3 Dev Module</b> e ative <b>USB CDC On Boot</b>.</li><li>Abra <code>teste-luva.ino</code> e clique em Carregar.</li><li>Abra o Monitor Serial em <b>115200</b>.</li></ol></div></div>''' + ok('o monitor repetir "sensor NAO encontrado". É o esperado: o sensor ainda não está ligado.') + "<p><b>Não carregou?</b> Segure BOOT, aperte e solte RST, solte BOOT e tente de novo. Se a porta nem aparece, troque o cabo USB.</p>", 1)
page("Sensor de rotação", wiring({"sensor"}) + conn([("VCC", "3.3", C["v3"]), ("GND", "G", "#222"), ("SDA", "6", C["sda"]), ("SCL", "7", C["scl"])]) + "<p>Os outros quatro pinos do sensor (XDA, XCL, AD0 e INT) ficam vazios.</p>" + ok("os números de inclinação mudarem quando você girar o sensor."), 2)
page("Contatos dos dedos", wiring({"dedos"}) + conn([("indicador", "4", C["ind"]), ("médio", "3", C["med"]), ("anelar", "1", C["ane"]), ("polegar", "G", "#222")]) + "<p>Por enquanto, use só quatro jumpers. Encoste a ponta de cada um na ponta do jumper do polegar.</p>" + ok("cada toque mostrar o nome do dedo certo, 50 vezes seguidas, sem falhar."), 3)
page("Motor de vibração", wiring({"motor"}) + "<ol><li>Vire a <b>face plana</b> do transistor para você, pernas para baixo: E, B, C da esquerda para a direita.</li><li>E vai no G. B vai no resistor, e o resistor no pino 10. C vai em um fio do motor.</li><li>O outro fio do motor vai no 3.3.</li><li>O diodo liga os dois fios do motor, com a <b>faixa preta do lado do 3.3</b>.</li></ol>" + warn("o modelo <b>P2N2222A</b> tem C e E trocados. Leia o que está escrito na peça.") + ok("o motor der um pulso curto a cada toque de dedo."), 4)
page("Bolinha com LED", f'<div class="two mid"><div>{svg(300, 260, g(circ(0, 0, 70, "#fff") + circ(0, 68, 11, "#ddd"), 80, 110) + t(80, 215, "1. furo de 5 mm", 13) + line(165, 110, 200, 110, "#111", 3) + "<path d=&quot;M200 103 L212 110 L200 117 Z&quot;/>".replace("&quot;", chr(34)) + g(ball(GREEN), 255, 105) + t(250, 215, "2. LED dentro", 13))}</div><div><ol><li>Fure a bolinha com a ponta de uma tesoura, devagar, girando.</li><li>A <b>perna longa</b> do LED vai no resistor, e o resistor no 3.3.</li><li>A <b>perna curta</b> vai no G.</li><li>Teste, encaixe o LED e só então cole.</li></ol></div></div>' + wiring({"led"}) + ok("a bolinha brilhar por igual, sem um ponto muito mais forte."), 5)
page("Pilhas e chave", wiring({"energia"}) + "<ol><li>Tire o cabo USB.</li><li>Solde um fio em cada pino das pontas do suporte de pilhas.</li><li>Com o multímetro, confirme de <b>4,5 a 4,9 V</b> e descubra qual lado é o +.</li><li>O + passa pela chave e vai ao <b>5V</b>. O − vai direto ao <b>G</b>.</li></ol>" + warn("+ e − trocados queimam a placa. Meça antes, não confie na cor do fio.") + ok("ligar a chave acender a bolinha, e cada toque fizer o motor vibrar, sem cabo nenhum."), 6)
st = hand(False, "".join(tip(x, y, c) for x, y, c, _ in PALM))
page("Costurar os contatos", f'<div class="two mid"><div>{svg(400, 470, st)}</div><div><ol><li>Vista a luva, junte cada dedo ao polegar e marque com caneta onde encostam.</li><li>Tire a luva. Com a linha condutiva, cubra cada marca com um quadrado de cerca de <b>1 cm</b>, em pontos bem juntos.</li><li>Leve a ponta da linha até o dorso do dedo e amarre com 3 nós em um fio comum (cabo L).</li><li>Cubra o nó com fita ou tubo termorretrátil.</li><li>Prenda o fio pelo dorso do dedo, com pontos frouxos e <b>2 cm de folga</b> em cada dobra.</li></ol></div></div>' + warn("duas linhas condutivas nunca podem se tocar. Dentro da luva, cubra as costuras com fita de tecido.") + ok("no multímetro (continuidade), cada almofada apitar com o próprio fio e com nenhum outro."), 7)
page("Montar na luva", f'<div class="two mid"><div>{svg(400, 470, hand(True, wires_back() + back_parts()))}</div><div><ol><li>Corte um retângulo de feltro ou papelão fino (6 × 8 cm) e costure nas costas da luva. É a base.</li><li>Prenda nele o sensor e a placa, com o USB-C para o pulso.</li><li>Refaça as ligações da protoboard com cabo L, <b>soldando</b>.</li><li>Isole cada solda com tubo termorretrátil. Coloque o tubo no fio <b>antes</b> de soldar.</li><li>Cole a bolinha sobre os nós dos dedos e o motor na ponta do indicador.</li><li>Prenda pilhas e chave no pulso com velcro.</li></ol></div></div><h3>Conferir antes de ligar</h3><table class="chk"><thead><tr><th>Multímetro em continuidade, sem pilhas</th><th>Deve</th></tr></thead><tbody><tr><td>5V com G</td><td><b>não</b> apitar</td></tr><tr><td>3.3 com G</td><td><b>não</b> apitar</td></tr><tr><td>GND do sensor com almofada do polegar</td><td>apitar</td></tr><tr><td>Almofada do indicador com a do médio</td><td><b>não</b> apitar</td></tr></tbody></table>' + ok("você abrir e fechar a mão 20 vezes e nada soltar nem disparar sozinho."), 8)
rh = f'<g transform="translate(400 0) scale(-1 1)">{hand(True, wires_back() + back_parts(RED, "ABCE").replace("MPU", "").replace("6050", ""))}</g>'
page("A luva direita", f'<div class="two mid"><div>{svg(400, 470, f"<g transform={chr(34)}translate(400 0) scale(-1 1){chr(34)}>{hand(True, wires_back())}</g>" + g(circ(0, 0, 24, RED + "66"), 184, 224) + g(mpu(), 200, 250, .42, rot=90) + g(board(), 224, 398, .36, rot=180) + g(battery(), 141, 408, .78) + g(motor(), 128, 108, .55))}</div><div><p>Repita as etapas 1 a 8, com três mudanças:</p><ol><li><b>LED vermelho</b> no lugar do verde. É pela cor que a webcam separa as mãos.</li><li><b>Peças espelhadas:</b> o polegar agora fica à esquerda, visto de costas.</li><li>Escreva <b>D</b> na placa com caneta permanente. Mais tarde, cada placa recebe o programa da sua mão.</li></ol><p>As ligações elétricas são <b>exatamente iguais</b>.</p></div></div>', 9)
page("Se algo não funcionar", '<table class="chk"><thead><tr><th>O que acontece</th><th>O que verificar</th></tr></thead><tbody><tr><td>"sensor NAO encontrado"</td><td>SDA no 6 e SCL no 7; trocar os dois é o erro mais comum. Depois, a solda dos pinos do sensor.</td></tr><tr><td>Dedo dispara sozinho</td><td>Linha condutiva encostando em outra, ou luva úmida.</td></tr><tr><td>Dedo não responde</td><td>Nó frouxo entre a linha e o fio. Teste com o multímetro.</td></tr><tr><td>Motor não vibra</td><td>Transistor invertido, ou faixa do diodo do lado errado.</td></tr><tr><td>Motor vibra sem parar</td><td>C e E em curto, ou o fio do pino 10 ligado no 3.3.</td></tr><tr><td>LED apagado</td><td>Pernas invertidas. Vire o LED.</td></tr><tr><td>Placa reinicia quando vibra</td><td>Pilhas fracas. Troque as três juntas.</td></tr><tr><td>Algo esquenta ou cheira</td><td><b>Desligue na hora.</b> Procure um curto entre 5V, 3.3 e G.</td></tr></tbody></table>')
page("Lista de compras", '<p>Preço e estoque conferidos nas páginas das lojas em <b>27/12/2026</b>. As quantidades servem para o <b>par</b>, com sobra das peças pequenas.</p>' + shop())
page("Sobre as lojas", f'''<p>Concentrei tudo em <b>duas lojas</b>. Espalhar por mais sites economizaria centavos em cada peça e custaria mais em frete.</p>
<table class="chk"><thead><tr><th>Loja</th><th>O que consegui verificar</th></tr></thead><tbody><tr><td><a href="https://www.saravati.com.br/">Saravati</a></td><td>Endereço físico na Rua Vitória, 39, Santa Efigênia, São Paulo, e CNPJ no site. Não encontrei a nota no Reclame Aqui.</td></tr><tr><td><a href="https://www.piscaled.com.br/">Piscaled</a></td><td>CNPJ, telefone e e-mail no site, com 330 placas em estoque. Não encontrei a nota no Reclame Aqui.</td></tr><tr><td><a href="https://www.eletrogate.com/">Eletrogate</a> (alternativa)</td><td>Selo RA Verificada no <a href="https://www.reclameaqui.com.br/empresa/eletrogate">Reclame Aqui</a>, mas com poucas avaliações para ter nota. Tem o <a href="https://www.eletrogate.com/acelerometro-e-giroscopio-3-eixos-6-dof-mpu-6050-gy-521">MPU-6050 por R$ 26,90</a> e a <a href="https://www.eletrogate.com/linha-condutiva-wearable-1m">linha condutiva por R$ 5,90</a>.</td></tr></tbody></table>
<p>Pague com cartão ou por um meio com proteção ao comprador. Se você mora em São Paulo, a Saravati fica na região da Santa Efigênia: ligue antes para confirmar retirada e estoque.</p>
<h3>Só se você ainda não tiver</h3><table class="chk"><tbody><tr><td><a href="{S}ferro-de-solda-power-40-hikari-21k403-127v.html">Ferro de solda Hikari 40 W, <b>127 V</b></a></td><td class="n">R$ 51,90</td></tr><tr><td><a href="{S}multimetro-digital-hikari-hm-1100.html">Multímetro Hikari HM-1100</a></td><td class="n">R$ 109,90</td></tr><tr><td><a href="{S}cabo-usb-x-usb-c-inova-cbo-5828-1-metro.html">Cabo USB x USB-C, 1 m</a> (confirme que transmite dados)</td><td class="n">R$ 14,90</td></tr></tbody></table>
<h3>Quer gastar menos no começo?</h3><p>Compre primeiro o material de <b>uma</b> luva. Se o teste da protoboard der certo, peça o resto. A desvantagem é pagar o frete duas vezes.</p>
<h3>Trocas que não funcionam</h3><ul><li><b>ESP32-C3 "Pro Mini"</b> no lugar da Super Mini: o formato é diferente do desenhado aqui.</li><li><b>Bateria de lítio</b> no lugar das pilhas: exige carregador ajustado e proteção. Fica para uma segunda versão.</li></ul>''')

CSS = """@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;background:#e9e9e6;font:15px/1.5 'Segoe UI',Arial,sans-serif;color:#111}
section{position:relative;width:794px;min-height:1122px;margin:20px auto;background:#fff;padding:52px 56px 60px;break-after:page}
svg{display:block;width:100%;height:auto;font-family:'Segoe UI',Arial,sans-serif}svg.wiring{max-width:660px;margin:0 auto}
h1{font-size:96px;letter-spacing:.04em;margin:0;line-height:1;font-weight:900}h2{font-size:32px;margin:0 0 14px;line-height:1.15}h3{font-size:17px;margin:20px 0 6px}
.cover{text-align:center;padding-top:60px}.cover svg{width:540px;margin:30px auto}.sub{font-size:19px}
.step{display:flex;align-items:center;gap:18px;margin-bottom:12px}.step h2{margin:0}.num{font-size:64px;font-weight:900;line-height:1}
.two{display:grid;grid-template-columns:1fr 1fr;gap:28px}.mid{align-items:center}.two svg{max-height:440px}
.parts{display:grid;grid-template-columns:repeat(4,1fr);gap:12px}.part{border:1.5px solid #111;padding:8px 10px;position:relative}.part svg{height:120px}.part .tag{position:absolute;top:8px;left:8px}
.tag{display:inline-block;background:#ffdb00;border-radius:50%;width:24px;height:24px;line-height:24px;text-align:center;font-size:13px}.pn{font-size:13px;line-height:1.3;min-height:34px}.pq{font-weight:800;font-size:18px}
table{border-collapse:collapse;width:100%;margin:10px 0;font-size:14px}td,th{padding:6px 8px;border-bottom:1px solid #ccc;text-align:left;vertical-align:top}th{border-bottom:2px solid #111}.n{text-align:right;white-space:nowrap}
.tot td{font-weight:700}.big td{font-size:17px;border-top:2px solid #111}.conn{width:auto;min-width:300px;margin:10px auto}.conn i{display:inline-block;width:14px;height:14px;border-radius:50%;margin-right:8px;vertical-align:-2px}
.ok,.warn{padding:10px 14px;margin:12px 0}.ok{background:#e4f5e8}.warn{background:#fff3bf}li{margin:5px 0}ol,ul{padding-left:22px}.cap{text-align:center;font-size:13px}a{color:#0b57d0}code{background:#eee;padding:1px 4px}
footer{position:absolute;bottom:24px;right:56px;font-weight:700}@media print{body{background:#fff}section{margin:0;height:1122px;overflow:hidden}*{print-color-adjust:exact;-webkit-print-color-adjust:exact}}
@media(max-width:820px){section{width:100%;min-height:0;margin:0 0 12px;padding:28px 18px 50px}.two{grid-template-columns:1fr}.parts{grid-template-columns:1fr 1fr}.cover svg{width:100%}}"""
Path(__file__).with_name("manual.html").write_text(f'<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Manual de montagem das luvas</title><style>{CSS}</style></head><body>{"".join(pages)}</body></html>', encoding="utf-8")
print(len(pages), "paginas", brl(sum(p[4] * p[5] for p in PARTS)))
