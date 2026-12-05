"""Profile art: a holographic trading card, a record sleeve with the work as a tracklist, and a call to action.
Pure SVG with SMIL and CSS animation, no scripts, so it animates on GitHub."""
import base64
INK, DEEP, BONE, MUTE, DIM = "#0f1115", "#16181e", "#f2eee4", "#a9a595", "#5d5b54"
RED, YEL, TEAL = "#e0401c", "#f5c242", "#3ec9b0"
SANS = "Segoe UI, Helvetica Neue, Helvetica, Arial, sans-serif"
MONO = "Consolas, Menlo, DejaVu Sans Mono, monospace"
PHOTO = base64.b64encode(open('/tmp/pfp.jpg', 'rb').read()).decode()
WIDE = base64.b64encode(open('/tmp/pfp_wide.jpg', 'rb').read()).decode()
HOLO = ['#ff6b6b', '#f5c242', '#7ee0a1', '#3ec9b0', '#6aa9ff', '#c58cff', '#ff6b6b']

def holo_grad(gid, dur=6):
    stops = "".join(f'<stop offset="{i/(len(HOLO)-1):.3f}" stop-color="{c}"/>' for i, c in enumerate(HOLO))
    return (f'<linearGradient id="{gid}" x1="0" y1="0" x2="1" y2="1" spreadMethod="reflect">{stops}'
            f'<animateTransform attributeName="gradientTransform" type="translate" values="-1 -1;1 1;-1 -1" dur="{dur}s" repeatCount="indefinite"/></linearGradient>')

def card():
    W, H = 900, 640
    x, y, w, h = 70, 40, 400, 560
    cx, cy = x + w / 2, y + h / 2
    abil = [("Attacker's eye", "Learns how systems break, builds what catches it."),
            ("Agency mode", "Runs High Energy Digital: brands, sites, growth."),
            ("AI alchemy", "Local image models, LLMs, generation experiments."),
            ("Final cut", "Edits video, makes content, runs social.")]
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
         f'aria-label="A holographic 1 of 1 trading card of Rohitkumar V N, rock3rzz, with the dog in the hat as the photo. Abilities: ' + "; ".join(f"{a}, {b}" for a, b in abil) + '. Security mind, creative hands. rk01.tech">',
         '<defs>', holo_grad('holo'), holo_grad('holo2', 9),
         '<linearGradient id="glare" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset="0.5" stop-color="#fff" stop-opacity="0.55"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>',
         f'<clipPath id="cardclip"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="20"/></clipPath>',
         f'<clipPath id="photo"><rect x="{x+26}" y="{y+76}" width="{w-52}" height="232" rx="6"/></clipPath>',
         '<filter id="grain" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="3"/><feColorMatrix values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 0.05 0"/></filter>',
         '<radialGradient id="glow" cx="0.3" cy="0.5" r="0.6"><stop offset="0" stop-color="#e0401c" stop-opacity="0.22"/><stop offset="1" stop-color="#e0401c" stop-opacity="0"/></radialGradient>',
         '</defs>',
         f'<rect width="{W}" height="{H}" fill="{INK}"/><rect width="{W}" height="{H}" fill="url(#glow)"/><rect width="{W}" height="{H}" filter="url(#grain)"/>']
    # card, tilting
    o.append(f'<g transform="translate({cx} {cy})"><g>'
             f'<animateTransform attributeName="transform" type="skewY" values="-2;2;-2" dur="7s" repeatCount="indefinite" additive="sum"/>'
             f'<animateTransform attributeName="transform" type="scale" values="1 1;0.985 1;1 1" dur="3.5s" repeatCount="indefinite" additive="sum"/>'
             f'<g transform="translate({-cx} {-cy})">')
    o.append(f'<rect x="{x+10}" y="{y+16}" width="{w}" height="{h}" rx="20" fill="#000" opacity="0.45"/>')
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="20" fill="url(#holo)"/>')
    o.append(f'<rect x="{x+10}" y="{y+10}" width="{w-20}" height="{h-20}" rx="13" fill="{DEEP}"/>')
    o.append(f'<rect x="{x+10}" y="{y+10}" width="{w-20}" height="{h-20}" rx="13" fill="url(#holo2)" opacity="0.10"/>')
    # header
    o.append(f'<text x="{x+26}" y="{y+56}" font-family="{SANS}" font-size="29" font-weight="800" fill="{BONE}" letter-spacing="-0.5">Rohitkumar V N</text>')
    o.append(f'<text x="{x+w-26}" y="{y+54}" text-anchor="end" font-family="{MONO}" font-size="13" font-weight="700" fill="{YEL}">1 OF 1</text>')
    # photo
    o.append(f'<rect x="{x+22}" y="{y+72}" width="{w-44}" height="240" rx="8" fill="url(#holo)"/>')
    o.append(f'<image x="{x+26}" y="{y+76}" width="{w-52}" height="232" clip-path="url(#photo)" preserveAspectRatio="xMidYMid slice" xlink:href="data:image/jpeg;base64,{WIDE}"/>')
    o.append(f'<rect x="{x+26}" y="{y+76}" width="{w-52}" height="232" rx="6" fill="url(#holo2)" opacity="0.18" style="mix-blend-mode:color-dodge"/>')
    # type line
    o.append(f'<rect x="{x+26}" y="{y+324}" width="{w-52}" height="1" fill="{BONE}" fill-opacity="0.15"/>')
    o.append(f'<text x="{x+26}" y="{y+346}" font-family="{SANS}" font-size="14" font-style="italic" fill="{MUTE}">Security mind, creative hands</text>')
    o.append(f'<text x="{x+w-26}" y="{y+346}" text-anchor="end" font-family="{MONO}" font-size="12" fill="{DIM}">rock3rzz</text>')
    o.append(f'<rect x="{x+26}" y="{y+358}" width="{w-52}" height="1" fill="{BONE}" fill-opacity="0.15"/>')
    for i, (a, d) in enumerate(abil):
        yy = y + 384 + i * 40
        o.append(f'<text x="{x+26}" y="{yy}" font-family="{SANS}" font-size="17" font-weight="800" fill="{RED}">{a.replace(chr(39), "&#8217;")}</text>')
        o.append(f'<text x="{x+26}" y="{yy+19}" font-family="{SANS}" font-size="13" fill="{BONE}" fill-opacity="0.78">{d}</text>')
    o.append(f'<text x="{x+26}" y="{y+h-20}" font-family="{MONO}" font-size="11" fill="{DIM}">No. 001 / 001</text>')
    o.append(f'<text x="{x+w-26}" y="{y+h-20}" text-anchor="end" font-family="{MONO}" font-size="11" fill="{DIM}">rk01.tech</text>')
    # glare sweep
    o.append(f'<g clip-path="url(#cardclip)"><rect x="{x-260}" y="{y-120}" width="140" height="{h+240}" fill="url(#glare)" opacity="0.5" transform="rotate(18 {cx} {cy})">'
             f'<animate attributeName="x" values="{x-260};{x+w+120};{x+w+120}" keyTimes="0;0.45;1" dur="5s" repeatCount="indefinite"/></rect></g>')
    o.append('</g></g></g>')
    # right side
    rx = 530
    o.append(f'<text x="{rx-8}" y="238" font-family="{SANS}" font-size="230" font-weight="900" fill="none" stroke="url(#holo)" stroke-width="2.5" letter-spacing="-10">RK</text>')
    o.append(f'<text x="{rx+6}" y="300" font-family="{SANS}" font-size="38" font-weight="800" fill="{BONE}" letter-spacing="-1">Security mind.</text>')
    o.append(f'<text x="{rx+6}" y="344" font-family="{SANS}" font-size="38" font-weight="800" fill="{RED}" letter-spacing="-1">Creative hands.</text>')
    for i, l in enumerate(["I run an agency, build my own tools,", "make content and bend local AI models", "into strange and useful things."]):
        o.append(f'<text x="{rx+6}" y="{392+i*26}" font-family="{SANS}" font-size="18" fill="{MUTE}">{l}</text>')
    o.append(f'<g><text x="{rx+6}" y="510" font-family="{MONO}" font-size="20" font-weight="700" fill="{YEL}">rk01.tech</text>'
             f'<path d="M{rx+128} 504h26m-9 -9l9 9-9 9" fill="none" stroke="{YEL}" stroke-width="2.5"><animateTransform attributeName="transform" type="translate" values="0 0;6 0;0 0" dur="1.4s" repeatCount="indefinite"/></path></g>')
    o.append('</svg>')
    open('assets/card.svg', 'w').write("\n".join(o))

def record():
    W, H = 900, 450
    sx, sy, ss = 50, 50, 330
    rcx, rcy, R = sx + ss / 2, sy + ss / 2, 150
    tracks = [("A", "01", "CryptoRot", "my tool, finds weak cryptography"),
              ("A", "02", "High Energy Digital", "my agency"),
              ("A", "03", "Safer Internet Project", "content and social media"),
              ("B", "04", "AI lab", "local image models and LLMs"),
              ("B", "05", "Final cut", "video editing and content"),
              ("B", "06", "Growth", "digital marketing")]
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Record sleeve rock3rzz Vol. 01 with the record sliding out. Tracklist: ' + "; ".join(f"{t}, {n}" for _, _, t, n in tracks) + '.">',
         '<defs><pattern id="dots" width="12" height="12" patternUnits="userSpaceOnUse" patternTransform="rotate(20)"><circle cx="6" cy="6" r="3.2" fill="#e0401c"/></pattern>',
         f'<radialGradient id="vin" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#1c1c1c"/><stop offset="1" stop-color="#060606"/></radialGradient>',
         '<linearGradient id="sheen" x1="0" y1="0" x2="1" y2="1"><stop offset="0.35" stop-color="#fff" stop-opacity="0"/><stop offset="0.5" stop-color="#fff" stop-opacity="0.18"/><stop offset="0.65" stop-color="#fff" stop-opacity="0"/></linearGradient>',
         f'<clipPath id="sleeve"><rect x="{sx}" y="{sy}" width="{ss}" height="{ss}"/></clipPath></defs>',
         f'<rect width="{W}" height="{H}" fill="{INK}"/>']
    # record: slides out once, then spins
    o.append(f'<g transform="translate(150 0)"><animateTransform attributeName="transform" type="translate" values="0 0;150 0" keyTimes="0;1" dur="1.6s" fill="freeze" calcMode="spline" keySplines="0.2 0.8 0.2 1"/>')
    o.append(f'<circle cx="{rcx}" cy="{rcy}" r="{R}" fill="url(#vin)"/>')
    for r_ in range(R - 8, 64, -6):
        o.append(f'<circle cx="{rcx}" cy="{rcy}" r="{r_}" fill="none" stroke="#2a2a2a" stroke-width="0.8"/>')
    o.append(f'<g><animateTransform attributeName="transform" type="rotate" from="0 {rcx} {rcy}" to="360 {rcx} {rcy}" dur="3s" repeatCount="indefinite"/>'
             f'<circle cx="{rcx}" cy="{rcy}" r="56" fill="{YEL}"/><circle cx="{rcx}" cy="{rcy}" r="56" fill="url(#dots)" opacity="0.35"/>'
             f'<text x="{rcx}" y="{rcy-14}" text-anchor="middle" font-family="{SANS}" font-size="20" font-weight="900" fill="{INK}">RK01</text>'
             f'<text x="{rcx}" y="{rcy+28}" text-anchor="middle" font-family="{MONO}" font-size="10" font-weight="700" fill="{INK}">SIDE A  33 RPM</text>'
             f'<circle cx="{rcx}" cy="{rcy}" r="5" fill="{INK}"/></g>')
    o.append(f'<circle cx="{rcx}" cy="{rcy}" r="{R}" fill="url(#sheen)"/></g>')
    # sleeve, risograph style
    o.append(f'<rect x="{sx+8}" y="{sy+10}" width="{ss}" height="{ss}" fill="#000" opacity="0.5"/>')
    o.append(f'<g clip-path="url(#sleeve)"><rect x="{sx}" y="{sy}" width="{ss}" height="{ss}" fill="{YEL}"/>'
             f'<circle cx="{sx+ss*0.68}" cy="{sy+ss*0.36}" r="118" fill="url(#dots)"/>'
             f'<text x="{sx+14}" y="{sy+ss-26}" font-family="{SANS}" font-size="190" font-weight="900" fill="{INK}" letter-spacing="-12">RK</text>'
             f'<text x="{sx+20}" y="{sy+34}" font-family="{MONO}" font-size="14" font-weight="700" fill="{INK}">rock3rzz</text>'
             f'<text x="{sx+ss-20}" y="{sy+34}" text-anchor="end" font-family="{MONO}" font-size="14" font-weight="700" fill="{INK}">VOL. 01</text></g>')
    # tracklist
    tx = 590
    o.append(f'<text x="{tx}" y="78" font-family="{SANS}" font-size="28" font-weight="800" fill="{BONE}" letter-spacing="-0.5">Vol. 01, now playing</text>')
    y = 118; ys = []
    for i, (side, n, t, d) in enumerate(tracks):
        if i == 0 or tracks[i-1][0] != side:
            o.append(f'<text x="{tx}" y="{y}" font-family="{MONO}" font-size="12" font-weight="700" fill="{YEL}" letter-spacing="2">SIDE {side}</text>')
            y += 28
        ys.append(y)
        o.append(f'<text x="{tx+20}" y="{y}" font-family="{MONO}" font-size="13" fill="{DIM}">{n}</text>')
        o.append(f'<text x="{tx+52}" y="{y}" font-family="{SANS}" font-size="18" font-weight="700" fill="{BONE}">{t}</text>')
        o.append(f'<text x="{tx+52}" y="{y+18}" font-family="{SANS}" font-size="13" fill="{MUTE}">{d}</text>')
        y += 46
    n = len(ys); vals = ";".join(f"0 {yy-ys[0]}" for yy in ys); kt = ";".join(f"{i/n:.4f}" for i in range(n))
    o.append(f'<path d="M{tx} {ys[0]-12}l10 6-10 6z" fill="{RED}"><animateTransform attributeName="transform" type="translate" calcMode="discrete" values="{vals}" keyTimes="{kt}" dur="{n*2.5}s" repeatCount="indefinite"/></path>')
    o.append('</svg>')
    open('assets/record.svg', 'w').write("\n".join(o))

def cta():
    W, H = 900, 190
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Got a brand, a site or a campaign? Let us make it loud. See my work at rk01.tech">',
         '<defs><pattern id="d2" width="10" height="10" patternUnits="userSpaceOnUse" patternTransform="rotate(20)"><circle cx="5" cy="5" r="2.4" fill="#0f1115"/></pattern></defs>',
         f'<rect width="{W}" height="{H}" fill="{YEL}"/>',
         f'<circle cx="{W-90}" cy="40" r="120" fill="url(#d2)" opacity="0.18"/>',
         f'<text x="44" y="78" font-family="{SANS}" font-size="40" font-weight="900" fill="{INK}" letter-spacing="-1">Got a brand, a site or a campaign?</text>',
         f'<text x="44" y="128" font-family="{SANS}" font-size="40" font-weight="900" fill="{RED}" letter-spacing="-1">Let&#8217;s make it loud.</text>',
         f'<rect x="44" y="146" width="240" height="2" fill="{INK}"/>',
         f'<text x="{W-100}" y="128" text-anchor="end" font-family="{MONO}" font-size="24" font-weight="700" fill="{INK}">rk01.tech</text>',
         f'<path d="M{W-86} 120h40m-12 -12l12 12-12 12" fill="none" stroke="{INK}" stroke-width="3.5"><animateTransform attributeName="transform" type="translate" values="0 0;8 0;0 0" dur="1.4s" repeatCount="indefinite"/></path>',
         '</svg>']
    open('assets/cta.svg', 'w').write("\n".join(o))

card(); record(); cta()
