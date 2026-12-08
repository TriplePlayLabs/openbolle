"""Draws design/what-openbolle-does-{light,dark}.svg and the matching PNGs (2x) for the README.

The PNGs are rendered with headless Chrome, with Figtree embedded so the letters match the site.
Run: python3 design/make_diagram.py [path to a Figtree .woff2 or .ttf]
Without a path it looks for the Figtree font in a bolleos checkout next to this repo."""
import base64, glob, os, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
W = 720

# the openBolle mark (bolleos design/logo/teken-voetjes.svg), drawn in a 100x100 box
MARK = ('<ellipse cx="34" cy="92" rx="12" ry="6.5" fill="#FF6A1A"/><ellipse cx="66" cy="92" rx="12" ry="6.5" fill="#FF6A1A"/>'
        '<circle cx="50" cy="46" r="44" fill="#FF6A1A"/><circle cx="54" cy="48" r="31" fill="#0B0B0D"/>'
        '<rect x="41" y="37" width="8" height="19" rx="4" fill="#FFFFFF"/>'
        '<path d="M55 45 Q61.5 53 68 45" fill="none" stroke="#FFFFFF" stroke-width="6" stroke-linecap="round"/>')

THEMES = {
    'light': dict(bg='#FFF1E6', ink='#141416', muted='#6B625B', card='#FFFFFF', edge='#EADBCD',
                  dev='#141416', dev_ink='#FFF1E6', dev_edge='#141416', srv='#FFD9BF', srv_ink='#141416',
                  link='#B8460C', sticker_edge='#FFFFFF'),
    'dark': dict(bg='#141416', ink='#FFF1E6', muted='#A39A92', card='#1F1F23', edge='#2E2E33',
                 dev='#0B0B0D', dev_ink='#FFF1E6', dev_edge='#FF6A1A', srv='#3A2418', srv_ink='#FFF1E6',
                 link='#FF8A4C', sticker_edge='#141416'),
}

STICKER = {'green': '#34C759', 'cyan': '#3CC8F0', 'yellow': '#FFD23F', 'pink': '#FF9BB0', 'white': '#FFFFFF'}


def sticker_w(text, size):
    return int(len(text) * size * 0.52) + 30


def sticker(x, y, text, colour, t, turn=-4, size=17):
    """a sticker in the house style: coloured pill, thick edge, a little turned, hard shadow"""
    w, h = sticker_w(text, size), size + 18
    return (f'<g transform="translate({x} {y}) rotate({turn} {w / 2} {h / 2})">'
            f'<rect x="0" y="3" width="{w}" height="{h}" rx="12" fill="#141416" opacity=".18"/>'
            f'<rect x="0" y="0" width="{w}" height="{h}" rx="12" fill="{STICKER[colour]}" stroke="{t["sticker_edge"]}" stroke-width="3"/>'
            f'<text x="{w / 2}" y="{h / 2 + size * 0.36}" text-anchor="middle" class="st" font-size="{size}">{text}</text></g>')


def corner_sticker(y, text, colour, t, turn):
    """a sticker on the top right corner of a card, inside the picture"""
    return sticker(W - 34 - sticker_w(text, 17), y - 16, text, colour, t, turn)


def card_height(lines):
    return 84 + (len(lines) - 1) * 34 + 34


def card(y, fill, edge, title, lines, ink, icon):
    out = [f'<rect x="24" y="{y}" width="{W - 48}" height="{card_height(lines)}" rx="22" fill="{fill}" stroke="{edge}" stroke-width="2"/>',
           icon, f'<text x="128" y="{y + 46}" class="name" fill="{ink}">{title}</text>']
    for i, line in enumerate(lines):
        out.append(f'<text x="128" y="{y + 84 + i * 34}" class="body" fill="{ink}">{line}</text>')
    return '\n  '.join(out)


def link(y, label, sub, t):
    """the connection between two cards: a double arrow, its name and what goes over it"""
    return (f'<path d="M77 {y + 6}v52m-8-42 8-10 8 10m-16 32 8 10 8-10" fill="none" stroke="{t["link"]}" stroke-width="3.4" '
            f'stroke-linecap="round" stroke-linejoin="round"/>'
            f'<text x="128" y="{y + 30}" class="link" fill="{t["link"]}">{label}</text>'
            f'<text x="128" y="{y + 55}" class="small" fill="{t["muted"]}">{sub}</text>')


APP = ['Map, navigation, traffic and speed cameras.',
       'Fuel and fast chargers nearby, and the weather.',
       'Apps from the store, such as Homey and Tesla.']
DEVICE = ['Speed, limit and fixed cameras from its own map.',
          'Two eyes that react to how you drive.',
          'A pet that grows up while you drive.',
          'Calls, messages and music from your phone.']
SERVER = ['Traffic and incidents from open data.',
          'Apps from the openBolle store.',
          'Anonymous traffic sharing',
          'Signed BolleOS updates.']


def svg(name):
    t = THEMES[name]
    parts = [f'<rect width="{W}" height="H" rx="28" fill="{t["bg"]}"/>',
             f'<text x="32" y="64" class="heading" fill="{t["ink"]}">What openBolle does</text>']

    y = 96
    phone = (f'<g fill="none" stroke="{t["ink"]}" stroke-width="3.4" stroke-linejoin="round" stroke-linecap="round">'
             f'<rect x="55" y="{y + 24}" width="44" height="72" rx="10"/><path d="M70 {y + 33}h14m-11 54h8"/></g>')
    parts += [card(y, t['card'], t['edge'], 'The openBolle app', APP, t['ink'], phone),
              corner_sticker(y, 'iPhone and Android', 'cyan', t, 3)]
    y += card_height(APP)
    parts.append(link(y, 'Bluetooth', 'The route, the internet, messages and music.', t))

    y += 72
    mark = f'<svg x="40" y="{y + 20}" width="76" height="76" viewBox="0 0 100 100">{MARK}</svg>'
    parts += [card(y, t['dev'], t['dev_edge'], 'openBolle in your car', DEVICE, t['dev_ink'], mark),
              corner_sticker(y, 'No internet needed', 'green', t, -3)]
    y += card_height(DEVICE)
    parts.append(link(y, 'Wi-Fi or the phone', 'It only talks to openbolle.nl.', t))

    y += 72
    server = (f'<g fill="none" stroke="{t["srv_ink"]}" stroke-width="3.4" stroke-linejoin="round" stroke-linecap="round">'
              f'<rect x="52" y="{y + 30}" width="52" height="18" rx="5"/><rect x="52" y="{y + 55}" width="52" height="18" rx="5"/>'
              f'<path d="M61 {y + 39}h3m-3 25h3"/></g>')
    parts += [card(y, t['srv'], t['srv'], 'openBolle server', SERVER, t['srv_ink'], server),
              sticker(414, y + 84 + 2 * 34 - 27, 'only if you say yes', 'yellow', t, -3)]
    y += card_height(SERVER)

    # iPhone and Android: how messages and music arrive
    parts += [f'<text x="32" y="{y + 44}" class="small" fill="{t["muted"]}">'
              f'<tspan class="strong" fill="{t["ink"]}">iPhone:</tspan> messages and music go straight to openBolle.</text>',
              f'<text x="32" y="{y + 72}" class="small" fill="{t["muted"]}">'
              f'<tspan class="strong" fill="{t["ink"]}">Android:</tspan> they go through the openBolle app.</text>',
              sticker(W - 34 - sticker_w('Voice: later', 15), y + 30, 'Voice: later', 'pink', t, -3, size=15)]
    height = y + 100
    body = '\n  '.join(parts).replace('height="H"', f'height="{height}"')
    desc = ('The openBolle app on iPhone or Android has the map, navigation, traffic, speed cameras, fuel and chargers nearby, '
            'and apps from the store. Over Bluetooth it gives the openBolle device the route, internet, messages and music. '
            'The device shows speed, the limit and fixed cameras from its own map without internet, has two eyes that react '
            'to your driving and a pet that grows up while you drive. Over Wi-Fi or the phone it talks only to the openBolle '
            'server, which brings traffic from open data, apps from the store, anonymous traffic sharing if you say yes, and '
            'signed updates. On iPhone messages and music go straight to the device, on Android through the app. Voice comes later.')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {height}" width="{W}" height="{height}" role="img" aria-labelledby="title desc" font-family="Figtree, system-ui, sans-serif">
  <title id="title">What openBolle does</title>
  <desc id="desc">{desc}</desc>
  <style>
    .heading{{font-size:38px;font-weight:800;letter-spacing:-1px}}
    .name{{font-size:30px;font-weight:800;letter-spacing:-.6px}}
    .body{{font-size:22px;font-weight:500}}
    .link{{font-size:22px;font-weight:700}}
    .small{{font-size:19px;font-weight:500}}
    .strong{{font-weight:800}}
    .st{{font-weight:800;fill:#141416}}
  </style>
  {body}
</svg>
''', height


def font_path():
    if len(sys.argv) > 1:
        return sys.argv[1]
    hits = glob.glob(os.path.join(HERE, '..', '..', 'bolleos', 'site', 'build*', 'assets', 'fonts', 'figtree-latin-wght-normal-*.woff2'))
    if not hits:
        sys.exit('Figtree not found: pass the path to a Figtree .woff2 or .ttf')
    return hits[0]


def render(svg_text, height, png):
    font = open(font_path(), 'rb').read()
    kind = 'woff2' if font[:4] == b'wOF2' else 'truetype'
    face = f"@font-face{{font-family:Figtree;font-weight:100 900;src:url(data:font/{kind};base64,{base64.b64encode(font).decode()}) format('{kind}')}}"
    with tempfile.TemporaryDirectory() as td:
        html = os.path.join(td, 'd.html')
        open(html, 'w').write(f'<html><head><style>{face}body{{margin:0;background:transparent}}svg{{display:block}}</style></head>'
                              f'<body>{svg_text}</body></html>')
        subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--default-background-color=00000000',
                        '--force-device-scale-factor=2', f'--window-size={W},{height}', '--virtual-time-budget=2000',
                        f'--screenshot={png}', 'file://' + html], check=True, capture_output=True)


for name in THEMES:
    text, h = svg(name)
    base = os.path.join(HERE, f'what-openbolle-does-{name}')
    open(base + '.svg', 'w').write(text)
    render(text, h, base + '.png')
    print('made', base + '.svg', 'and .png')
