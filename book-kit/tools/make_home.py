#!/usr/bin/env python3
"""Build the front pages of the open "iPad sites" website from ipad-home/data.json.

    python3 book-kit/tools/make_home.py

Writes ipad-home/index.html (four doors: Tools, KS3, KS4, KS5), one installable page for each of those in ks3/, ks4/, ks5/ and tools/, teacher/, teacher/dt/ (not linked from home) and one page per GCSE
topic in teacher/dt/gcse/<slug>/. The lesson files themselves (board page, notes sheet, PowerPoint, print pack without
its answer key) already sit in each topic folder. build_ipad_site.py copies the whole ipad-home folder to the site root.
No logins, no forms, nothing sent anywhere: plain pages and files.
"""
import html, json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
HOME = ROOT / 'ipad-home'
E = html.escape

# student workbooks: folder, title, key stage, spec label (sorted within a key stage by spec)
WORKBOOKS = [
    ('ks3-electronics', 'Circuit Lab: electronics', 'ks3', 'KS3 electronics'),
    ('circuit-build', 'Sound circuit build guide', 'ks3', 'Year 8 electronics'),
    ('tin-can-lamp', 'Upcycled tin can lamp', 'ks3', 'Year 9 · 1960s or 1980s lamp'),
    ('gcse-revision', 'GCSE revision', 'ks4', 'Paper 1 revision app · booklets and self-check'),
    ('smart-modern-composite', 'Smart, modern & composite materials', 'ks4', '3.1.3'),
    ('systems-electronics', 'Systems & electronics', 'ks4', '3.1.4'),
    ('levers-linkages', 'Levers & linkages', 'ks4', '3.1.5'),
    ('cams-gears-pulleys', 'Cams, gears & pulleys', 'ks4', '3.1.5'),
    ('material-properties', 'Material properties', 'ks4', '3.1.6'),
    ('papers-boards', 'Papers & boards', 'ks4', '3.1.6'),
    ('woods-and-timbers', 'Woods & timbers', 'ks4', '3.1.6'),
    ('metals-alloys', 'Metals & alloys', 'ks4', '3.1.6'),
    ('polymers', 'Polymers', 'ks4', '3.1.6'),
    ('textiles', 'Textiles', 'ks4', '3.1.6'),
    ('nea-practice', 'NEA practice run', 'ks4', 'NEA'),
    ('nea-alevel', 'A level NEA practice', 'ks5', 'NEA'),
    ('grooved-pine', 'The Grooved Pine Challenge', 'ks5', 'Y12 design & make · NEA grids 1–4'),
    ('critical-path', 'Critical path analysis', 'ks5', 'Y13 revision · Edexcel topic 12.2'),
    ('alevel-revision', 'Product Design revision', 'ks5', 'Paper 1 revision app · booklets and self-check'),
    ('heic-to-jpeg', 'HEIC to JPEG', 'tools', 'Turn iPad photos into ordinary JPEGs'),
    ('drawing-to-svg', 'Drawing to SVG', 'tools', 'Pen drawing photo to vector file'),
]
WB = {w[0]: w for w in WORKBOOKS}

# one-off lessons: single student pages kept on the teacher side for reuse. They are not listed on the home page;
# the teacher gives the class the link. folder, title, who it is for, how long, what it is, teacher notes
ONE_OFFS = [
    ('smart-materials-challenge', 'Smart materials design challenge', 'GCSE · AQA 3.1.3', 'About 30 minutes, plus a homework question',
     'Students design something off the wall, such as a superhero costume, that uses at least two smart materials.',
     ['2 minutes: the brief, with stimulus and response explained.',
      '5 minutes: a six-question quick check. The material cards blur until it is finished.',
      '20 minutes: sketch the design on the page, then say where each smart material goes, what sets it off and what it does.',
      'Homework: a 4-mark question on why a smart material beats a normal one.',
      'Students save the page as a PDF and hand it in on Showbie. Nothing is sent from the page.']),
    ('compound-cut', 'Reindeer: cutting a 3D shape on the Hegner', 'Year 10 and Year 12 · workshop skills', 'One or two lessons',
     'A step-by-step for cutting one 3D shape from a pine block using a side template and a top template: trace both, cut the side shape, tape the offcut back on, cut the top shape, then sand. Scrubbable animations show each stage, with your photos of the tenon saw, coping saw and Hegner.',
     ['Students open it from the Year 10 app, or from the link on this page.',
      'Twelve steps. Straight lines use the tenon saw, curves use the coping saw or the Hegner, and the guide asks for a mixture of hand and machine.',
      'The drawn shape is a simplified version of the real templates. It shows the method, not the exact outline.',
      'The Hegner step says only when your teacher says, with goggles, hair tied back and one person at the machine. Change the wording if your rules differ.',
      'Nothing is collected. It only remembers which step the student is on.']),
    ('thermoform-bauble', 'Thermoforming a Christmas bauble', 'Year 10 and Year 12 · thermoplastics', 'One lesson',
     'Students warm a flat 3D-printed disc with a hair dryer until it is soft, press it in the two-part mould to make half a bauble, then decorate it. Eight steps with scrubbable animations, a short explanation of thermoplastics and thermosetting plastics, and a four-question quick check.',
     ['Students open it from the Year 10 app, or from the link on this page.',
      'The guide assumes the discs are printed in PLA. Students heat them with a hair dryer, holding the disc by its tab.',
      'Former pushed straight down, hold for a count of 30. Decorating with permanent markers comes after forming.',
      'The quick check gives instant feedback and lets students try again. Nothing is recorded.',
      'Two domes clip together to make one bauble, so each student needs two discs.']),
    ('winter-wonderland', 'Year 7 Winter Wonderland hand-in', 'Year 7 · plywood Winter Wonderland project', 'About 20 minutes',
     'A short workshop diary. Students photograph their work so far, say what they have done, write a what went well and an even better if, then make a one or two page PDF to hand in on Showbie.',
     ['Students open it from the Year 7 app: Year 7, then Mr Porter.',
      'They type a first name and class, take one to three photos, tick what they have used and write three short answers.',
      'The hand-in button only wakes up when everything is filled in: 15 words for what they did, 8 each for the other two.',
      'It makes a PDF and opens the iPad share list. They tap Showbie, or Save to Files and then add it in Showbie.',
      'The name and class only go onto the PDF. Nothing is sent from the page, and the camera needs no permission pop-up.']),
    ('board:year7-making-steps', 'Year 7: today\'s making steps', 'Year 7 · practical lesson', 'On the board for the whole lesson',
     'A board page that cycles through six cards: cut the base, smooth the edges, colour the backboard, cut extra pieces, plan the acrylic pieces, stay safe.',
     ['Put it on the board at the start of a practical lesson and leave it running.',
      'It is a page for the board, not for students, so there is no student link.',
      'It needs the internet for its fonts; without it the page still works in a plain font.']),
    ('board:year7-lego-challenge', 'Year 7: Winter Brick Challenge', 'Year 7 · building bricks · end-of-term lesson', 'On the board, pairs build with bricks',
     'A brick-styled spinning wheel picks a winter build challenge (snowman, sleigh, tallest tree, igloo, bridge over a frozen river and more), with an optional twist such as only 3 colours or a moving part. A countdown timer grows, turns orange then red and flashes as time runs out, with giant numbers for the last 10 seconds and a Bricks down! screen at the end.',
     ['Spin the wheel (or press S), then press Start (or space) when every pair is ready.',
      'Each challenge is 5 minutes by default; change it with the minutes menu. Challenges do not repeat until all 12 have come up.',
      'Turn twists off if a group needs it simpler. With the One builds, one directs twist, a SWAP! banner appears at halfway.',
      'Next round, after Bricks down!, resets the timer ready for another spin.']),
    ('board:year7-clock-finish', 'Year 7: finishing your clock', 'Year 7 · Winter Wonderland clock · practical lesson', 'On the board for the whole lesson',
     'A board page that cycles through six cards: colour and paint, final decorations, drill the 7.5 mm hole for the clock shaft, make the clock hands (from HIPS if needed), stay safe, and the last 15 minutes. A Pack up button turns the board into a 15-minute pack-up and record screen.',
     ['Put it on the board at the start of the lesson and leave it running.',
      'Press Pack up with about 15 minutes left: it shows the pack-up steps and a countdown, ending with students recording the lesson in their iPad booklet.',
      'The drill card says students drill only with you at the pillar drill. Change the wording if your rules differ.',
      'It is a page for the board, not for students, so there is no student link.']),
    ('page:christmas-cards', 'Christmas mechanism cards', 'Year 10 · mechanical devices', 'One or two lessons',
     'Students build a moving Christmas card. Seven designs: a bell crank (rising star), a push/pull linkage (nodding reindeer), a box fold, a V-fold, a slider, a lever and a wheel. The page is animated step-by-step instructions for each one, to follow on an iPad or the board.',
     ['Print the template PDFs at 100% on thin card (160 to 200 gsm). Each card also needs a folded A4 outer card.',
      'Rising star needs 3 split pins. Nodding reindeer needs 5.',
      'Students tap Next to see each step animate, or you can run “Play all” on the board.',
      'Presents and Tree need no pins. Sleigh needs glue only. Snowman needs 2 split pins and Wheel needs 1.',
      'Sleigh, Snowman and Wheel have a slot or window to cut with a craft knife.']),
    ('page:bridge-lab', 'Bridge lab', 'Year 7 · Bridge Challenge', 'Use across the three lessons',
     'Students draw a bridge across the 60 cm gap using the same kit as the real challenge (25 narrow straws, 5 wide straws, 50 cm of wire and 2 m of masking tape), add weights until something fails, then improve it. The app shows which pieces are squashed or stretched, what failed first and whether the design fits inside the kit.',
     ['Best after the research lesson, before teams commit to a final design.',
      'Students choose a material, then drag between dots to add a piece. The card road is already in place.',
      'Weights can go in the middle or spread along the road. Ask teams to change one thing at a time and test again.',
      'The weights are estimates for comparing designs. The real test decides.',
      'It assumes straws are up to 20 cm long and each joint uses about 8 cm of tape.',
      'Nothing is sent anywhere. The design is kept only on that iPad.']),
]
# files to offer for download beside a 'page:' one-off (they live in the page's own folder)
PAGE_FILES = {'christmas-cards': [('Christmas-card-linkages.pdf', 'Templates: bell crank and push/pull (PDF)'), ('Christmas-card-mechanisms.pdf', 'Templates: five simpler mechanisms (PDF)')]}
PAGE_OPEN = {'bridge-lab': 'Open the Bridge lab'}
WB.update({o[0]: (o[0], o[1], 'one-off', o[2]) for o in ONE_OFFS if ':' not in o[0]})
NEA_GCSE = [('a', 'Identifying & investigating design possibilities'), ('b', 'Producing a design brief & specification'), ('c', 'Generating design ideas'), ('d', 'Developing design ideas'), ('e', 'Realising design ideas'), ('f', 'Analysing & evaluating')]
NEA_ALEVEL = [(1, 'Identification & investigation of a design possibility'), (2, 'Investigation of needs & research'), (3, 'Specification'), (4, 'Design ideas'), (5, 'Development of design ideas'), (6, 'Final design solution'), (7, 'Review of development & final design'), (8, 'Communication of design ideas'), (9, 'Tools & equipment'), (10, 'Quality & accuracy'), (11, 'Testing & evaluation')]
# year-group apps: one page per year that students add to their Home Screen once. It lists only what that year needs.
# an entry is a workbook folder, or ('page', path, title, small print) for a plain page at the top of the site,
# or ('section', heading, [entries]) for a headed group, or ('teacher', folder, name, [entries]) for a teacher's own page inside the year
GCSE_BOOKS = ['smart-modern-composite', 'systems-electronics', 'levers-linkages', 'cams-gears-pulleys', 'material-properties', 'papers-boards', 'woods-and-timbers', 'metals-alloys', 'polymers', 'textiles']
YEARS = {
    7: [('section', 'Group projects', [('page', 'bridge-lab', 'Bridge lab', 'Bridge Challenge · design it, load it, improve it')]),
        ('teacher', 'mr-porter', 'Mr Porter', ['winter-wonderland'])],
    8: ['ks3-electronics', 'circuit-build'],
    9: ['tin-can-lamp'],
    10: GCSE_BOOKS + ['nea-practice', 'smart-materials-challenge', 'compound-cut', 'thermoform-bauble', ('page', 'christmas-cards', 'Christmas mechanism cards', 'Animated build instructions')],
    11: ['gcse-revision'] + GCSE_BOOKS,
    12: ['compound-cut', 'thermoform-bauble', 'grooved-pine', 'nea-alevel', 'alevel-revision'],
    13: ['alevel-revision', 'critical-path', 'nea-alevel'],
}
def year_titles(items):
    out = []
    for i in items:
        if isinstance(i, str): out.append(WB[i][1])
        elif i[0] == 'page': out.append(i[2])
        else: out += year_titles(i[-1])
    return out

YEAR_TOOLS = ['heic-to-jpeg', 'drawing-to-svg']
YEAR_COL = {7: '#1e5c3a', 8: '#8f3d22', 9: '#2456a6', 10: '#6b3fa0', 11: '#b3261e', 12: '#0f6b74', 13: '#3a4048'}

STAGES = [('ks3', 'Key Stage 3', 'Years 7 to 9'), ('ks4', 'Key Stage 4', 'GCSE · AQA Design & Technology 8552'), ('ks5', 'Key Stage 5', 'A level · Edexcel Design & Technology (Product Design)'), ('tools', 'Tools', 'Small apps that run on your iPad. Nothing is uploaded.')]


def page(path, title, crumbs, body, depth):
    up = '../' * depth
    nav = ''.join(f'<a href="{up}{h}">{E(t)}</a><span>›</span>' for t, h in crumbs)
    out = f'''<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex">
<title>{E(title)} · BSP</title>
<link rel="stylesheet" href="{up}site.css">
</head><body>
<header><div class="in"><a class="brand" href="{up}">THE BRITISH SCHOOL OF PARIS</a><nav>{nav}<b>{E(title)}</b></nav></div></header>
<main>{body}</main>
<footer>No sign-in and nothing is collected: these pages and files work like a book on a shelf. Workbook answers stay on your own iPad.</footer>
</body></html>
'''
    p = HOME / path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(out)


def wb_card(folder, up, note=''):
    f, t, ks, spec = WB[folder]
    return (f'<a class="wb" href="{up}{f}/ipad/"><img src="{up}book-kit/icons/{f}-192.png" alt="">'
            f'<span><b>{E(t)}</b><small>{E(note or spec)}</small></span></a>')


def year_apps():
    """ipad-home/y7 ... y13: the page, its Home Screen details, an offline cache and icons."""
    import hashlib
    for y, items in YEARS.items():
        d = HOME / f'y{y}'; d.mkdir(exist_ok=True)
        col = YEAR_COL[y]
        for n in (180, 192, 512):
            if (d / f'icon-{n}.png').exists():
                continue   # icons are kept in the repo, so the site build does not need the drawing library
            from PIL import Image, ImageDraw, ImageFont
            font = lambda k: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', k)
            im = Image.new('RGB', (n, n), col); dr = ImageDraw.Draw(im)
            dr.text((n / 2, n * .30), 'D&T', font=font(int(n * .2)), fill='#ffffff', anchor='mm')
            dr.text((n / 2, n * .62), f'Y{y}', font=font(int(n * .4)), fill='#ffffff', anchor='mm')
            im.save(d / f'icon-{n}.png')
        files = ['./', 'index.html', 'app.webmanifest', '../site.css', '../fonts/lexend.css', '../fonts/files/lexend-latin-wght-normal.woff2', 'icon-180.png', 'icon-192.png']

        def card(it, up='../'):
            if isinstance(it, str):
                f, t, _, spec = WB[it]; files.append(f'../book-kit/icons/{f}-192.png')
                return f'<a class="wb" href="{up}{f}/ipad/"><img src="{up}book-kit/icons/{f}-192.png" alt=""><span><b>{E(t)}</b><small>{E(spec)}</small></span></a>'
            _, path, t, small = it
            return (f'<a class="wb" href="{up}{path}/"><span style="flex:none;width:64px;height:64px;border-radius:14px;background:{col};color:#fff;display:grid;place-items:center;font-weight:700;font-size:22px">{E(t[0])}</span>'
                    f'<span><b>{E(t)}</b><small>{E(small)}</small></span></a>')
        tile = lambda txt: f'<span style="flex:none;width:64px;height:64px;border-radius:14px;background:{col};color:#fff;display:grid;place-items:center;font-weight:700;font-size:22px">{E(txt)}</span>'
        plain = [i for i in items if isinstance(i, str) or i[0] == 'page']
        secs = f'<section><h2>Your workbooks</h2><div class="wbs">{"".join(card(i) for i in plain)}</div></section>' if plain else ''
        secs += ''.join(f'<section><h2>{E(i[1])}</h2><div class="wbs">{"".join(card(j) for j in i[2])}</div></section>' for i in items if not isinstance(i, str) and i[0] == 'section')
        teachers = [i for i in items if not isinstance(i, str) and i[0] == 'teacher']
        if teachers:
            secs += '<section><h2>Your teachers</h2><div class="wbs">' + ''.join(f'<a class="wb" href="{t[1]}/">{tile("".join(w[0] for w in t[2].split())[:2])}<span><b>{E(t[2])}</b><small>{E(", ".join(year_titles(t[3])))}</small></span></a>' for t in teachers) + '</div></section>'
        for t in teachers:   # the teacher's own page inside this year
            files.append(f'{t[1]}/'); (d / t[1]).mkdir(exist_ok=True)
            (d / t[1] / 'index.html').write_text(f'''<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><meta name="robots" content="noindex">
<title>{E(t[2])} · D&amp;T Year {y}</title><meta name="theme-color" content="{col}"><link rel="apple-touch-icon" href="../icon-180.png">
<link rel="stylesheet" href="../../site.css"><style>header{{background:{col}}}</style>
</head><body>
<header><div class="in"><span class="brand">THE BRITISH SCHOOL OF PARIS</span><nav><a href="../">Year {y}</a><span>›</span><b>{E(t[2])}</b></nav></div></header>
<main><h1>{E(t[2])}</h1>
<section><h2>Your work</h2><div class="wbs">{"".join(card(i, "../../") for i in t[3])}</div></section>
<p style="margin-top:18px"><a href="../" style="font-weight:600">‹ Back to Year {y}</a></p></main>
<footer>No sign-in and nothing is collected. Your answers stay on your own iPad.</footer>
</body></html>
''')
        body = f'''<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><meta name="robots" content="noindex">
<title>D&amp;T Year {y}</title>
<meta name="apple-mobile-web-app-capable" content="yes"><meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-title" content="D&amp;T Year {y}"><meta name="theme-color" content="{col}">
<link rel="manifest" href="app.webmanifest"><link rel="apple-touch-icon" href="icon-180.png">
<link rel="stylesheet" href="../site.css">
<style>header{{background:{col}}}#install{{background:#fff7dc;border:1px solid #e6cf7a;border-radius:14px;padding:14px 16px;margin:0 0 18px}}#install ol{{margin:8px 0 0;padding-left:22px}}#install li{{margin:4px 0}}.standalone #install{{display:none}}.keep{{color:#5d6862;font-size:15px}}</style>
</head><body>
<header><div class="in"><span class="brand">THE BRITISH SCHOOL OF PARIS</span><nav><b>Design &amp; Technology · Year {y}</b></nav></div></header>
<main>
<div id="install"><b>Put this on your Home Screen first</b>
<ol><li>Tap the <b>Share</b> button (the square with an arrow) in Safari.</li><li>Tap <b>Add to Home Screen</b>, then <b>Add</b>.</li><li>Close Safari and open <b>D&amp;T Year {y}</b> from your Home Screen.</li></ol>
<p class="keep" style="margin:8px 0 0">Always open your workbooks from that icon. Your work is saved inside it, on this iPad.</p></div>
<h1>Year {y}</h1>
{secs}
<section><h2>Tools</h2><div class="wbs">{''.join(card(i) for i in YEAR_TOOLS)}</div></section>
<p class="keep">Inside a workbook, tap the green Home tab on the left edge to come back here. New workbooks appear here by themselves when your teacher adds them.</p>
</main>
<footer>No sign-in and nothing is collected. Your answers stay on your own iPad.</footer>
<script>
try{{localStorage.setItem('bsp-dt-hub',new URL('./',location.href).pathname)}}catch(e){{}}
if(window.navigator.standalone||(window.matchMedia&&matchMedia('(display-mode: standalone)').matches))document.documentElement.classList.add('standalone');
if('serviceWorker' in navigator&&location.protocol==='https:')navigator.serviceWorker.register('sw.js').catch(function(){{}});
</script>
</body></html>
'''
        (d / 'index.html').write_text(body)
        (d / 'app.webmanifest').write_text(json.dumps({'name': f'D&T Year {y} · BSP', 'short_name': f'D&T Year {y}', 'start_url': './', 'scope': '../', 'display': 'standalone', 'background_color': '#eef1ec', 'theme_color': col,
                                                      'icons': [{'src': 'icon-192.png', 'sizes': '192x192', 'type': 'image/png'}, {'src': 'icon-512.png', 'sizes': '512x512', 'type': 'image/png'}]}, indent=1))
        h = hashlib.sha1((body + json.dumps(files)).encode()).hexdigest()[:12]
        (d / 'sw.js').write_text(f"""// Offline copy of the Year {y} menu. The page is always fetched fresh when there is internet, so new workbooks appear.
const CACHE = 'dt-year-{y}-{h}';
const FILES = {json.dumps(sorted(set(files)))};
self.addEventListener('install', (e) => {{ e.waitUntil(caches.open(CACHE).then((c) => Promise.all(FILES.map((f) => c.add(f).catch(() => {{}})))).then(() => self.skipWaiting())); }});
self.addEventListener('activate', (e) => {{ e.waitUntil(caches.keys().then((ks) => Promise.all(ks.filter((k) => k.startsWith('dt-year-{y}-') && k !== CACHE).map((k) => caches.delete(k)))).then(() => self.clients.claim())); }});
self.addEventListener('fetch', (e) => {{
  const r = e.request; if (r.method !== 'GET') return;
  if (r.mode === 'navigate') {{ e.respondWith(fetch(r).then((res) => {{ const cp = res.clone(); caches.open(CACHE).then((c) => c.put('./', cp)); return res; }}).catch(() => caches.match('./'))); return; }}
  e.respondWith(caches.match(r, {{ ignoreVary: true }}).then((hit) => hit || fetch(r)));
}});
""")

# key-stage apps: the home page is four doors (Tools, KS3, KS4, KS5). Each door is a page a student can add to the
# Home Screen once to get everything in that key stage, or they can open one workbook and add just that.
# a group is (heading, small print, [workbook folder | ('page', path, title, small print)])
STAGE_APPS = [
    ('ks3', 'Key Stage 3', 'KS3', 'Years 7 to 9', '#14284b', '#ffffff', [
        ('Year 7', '', [('page', 'bridge-lab', 'Bridge lab', 'Bridge Challenge · design it, load it, improve it'), 'winter-wonderland']),
        ('Year 8', '', ['ks3-electronics', 'circuit-build']),
        ('Year 9', '', ['tin-can-lamp'])]),
    ('ks4', 'Key Stage 4', 'KS4', 'GCSE · AQA 8552', '#a81c2b', '#ffffff', [
        ('Revision', 'Everything for the written paper in one app.', ['gcse-revision']),
        ('NEA', 'Practise every section before the real thing.', ['nea-practice']),
        ('Theory workbooks', 'One for each part of the specification.', GCSE_BOOKS),
        ('Year 10 lessons', 'Single lessons and making tasks.', ['smart-materials-challenge', 'compound-cut', 'thermoform-bauble', ('page', 'christmas-cards', 'Christmas mechanism cards', 'Animated build instructions')])]),
    ('ks5', 'Key Stage 5', 'KS5', 'A level · Edexcel 9DT0', '#c79a1e', '#14284b', [
        ('Revision', 'Everything for the written paper in one app.', ['alevel-revision']),
        ('Year 12', '', ['grooved-pine', 'compound-cut', 'thermoform-bauble']),
        ('Year 13', '', ['critical-path']),
        ('NEA', '', ['nea-alevel'])]),
    ('tools', 'Tools', 'Tools', 'Small apps for your iPad', '#22355a', '#ffffff', [
        ('Tools', 'They run on your iPad. Nothing is uploaded.', ['heic-to-jpeg', 'drawing-to-svg'])]),
]


def stage_apps():
    """ipad-home/index.html plus ipad-home/ks3, ks4, ks5 and tools: each one a page that can sit on the Home Screen."""
    import hashlib
    topnav = lambda here, up: '<div class="doors">' + ''.join(f'<a href="{up}{k}/"{" class=on" if k == here else ""}>{E(s)}</a>' for k, _, s, *_ in STAGE_APPS) + '</div>'
    head = lambda title, up, extra='': f'''<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><meta name="robots" content="noindex">
<title>{E(title)} · BSP</title>
{extra}<link rel="stylesheet" href="{up}site.css">
</head><body>
'''
    foot = '<footer>No sign-in and nothing is collected. Your answers stay on your own iPad.</footer>'

    def flat(groups):
        return [i for g in groups for i in g[2]]

    def card(it, col, fg, files=None):
        if isinstance(it, str):
            f, t, ks, spec = WB[it]
            if files is not None: files.append(f'../book-kit/icons/{f}-192.png')
            note = ('AQA ' + spec) if spec[:1].isdigit() else spec
            return f'<a class="wb" href="../{f}/ipad/"><img src="../book-kit/icons/{f}-192.png" alt=""><span><b>{E(t)}</b><small>{E(note)}</small></span></a>'
        _, path, t, small = it
        return f'<a class="wb" href="../{path}/"><span class="let" style="background:{col};color:{fg}">{E(t[0])}</span><span><b>{E(t)}</b><small>{E(small)}</small></span></a>'

    # the four pages
    for k, name, short, sub, col, fg, groups in STAGE_APPS:
        d = HOME / k; d.mkdir(exist_ok=True)
        for n in (180, 192, 512):
            if (d / f'icon-{n}.png').exists():
                continue   # icons are kept in the repo, so the site build does not need the drawing library
            from PIL import Image, ImageDraw, ImageFont
            font = lambda z: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', z)
            im = Image.new('RGB', (n, n), '#14284b'); dr = ImageDraw.Draw(im)
            dr.rectangle([0, n * .80, n, n * .90], fill='#c79a1e'); dr.rectangle([0, n * .90, n, n], fill='#a81c2b')
            dr.text((n / 2, n * .24), 'D&T', font=font(int(n * .17)), fill='#e6c35a', anchor='mm')
            dr.text((n / 2, n * .54), short, font=font(int(n * (.34 if len(short) < 4 else .25))), fill='#ffffff', anchor='mm')
            im.save(d / f'icon-{n}.png')
        files = ['./', 'index.html', 'app.webmanifest', '../site.css', '../fonts/lexend.css', '../fonts/files/lexend-latin-wght-normal.woff2', 'icon-180.png', 'icon-192.png']
        n_all = len(flat(groups))
        n_one = sum(1 for g in groups if len(g[2]) < 3) if len(groups) > 2 else 0
        one = lambda its: (' one s3' if n_one == 3 else ' one') if n_one and len(its) < 3 else ''
        secs = ''
        for h, small, items in groups:
            secs += (f'<section class="grp{one(items)}"><h2>{E(h)}</h2>' + (f'<p class="sub">{E(small)}</p>' if small else '')
                     + f'<div class="wbs">{"".join(card(i, col, fg, files) for i in items)}</div></section>')
        if k != 'tools':
            tg = STAGE_APPS[-1]
            secs += f'<section class="grp"><h2>Tools</h2><div class="wbs">{"".join(card(i, tg[4], tg[5], files) for i in flat(tg[6]))}</div></section>'
        app = f'D&T {short}'
        body = head(app, '../', f'<meta name="apple-mobile-web-app-capable" content="yes"><meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-title" content="{E(app)}"><meta name="theme-color" content="#14284b">\n<link rel="manifest" href="app.webmanifest"><link rel="apple-touch-icon" href="icon-180.png">\n') + f'''<header><div class="in"><a class="brand" href="../">THE BRITISH SCHOOL OF PARIS</a><nav><a class="hm" href="../">Design &amp; Technology</a><span class="hm">›</span><b>{E(name)}</b></nav>{topnav(k, "../")}</div></header>
<main>
<div class="top"><div><h1>{E(name)}</h1><p class="sub">{E(sub)} · {n_all} {"app" if n_all == 1 else "apps"}</p></div></div>
<div id="install" class="ksi"><img src="icon-192.png" alt="">
<div class="say"><b>One icon for all of {E(name)}</b><span>Add this page to your Home Screen and everything below opens from it.</span></div>
<ol><li>Tap <b>Share</b> in Safari (the square with an arrow).</li><li>Tap <b>Add to Home Screen</b>, then <b>Add</b>.</li><li>Open <b>{E(app)}</b> from your Home Screen.</li></ol>
<p class="or"><b>Only want one?</b> Tap it below, then add that one to your Home Screen in the same way.</p></div>
<div class="grps">{secs}</div>
<p class="keep">Your work is saved on this iPad, inside the icon you opened it from, so always open a workbook the same way. New workbooks appear here by themselves.</p>
</main>
{foot}
<script>
var sa=window.navigator.standalone||(window.matchMedia&&matchMedia('(display-mode: standalone)').matches);
if(sa){{document.documentElement.classList.add('standalone');try{{localStorage.setItem('bsp-dt-hub',new URL('./',location.href).pathname)}}catch(e){{}}}}
if('serviceWorker' in navigator&&location.protocol==='https:')navigator.serviceWorker.register('sw.js').catch(function(){{}});
</script>
</body></html>
'''
        (d / 'index.html').write_text(body)
        (d / 'app.webmanifest').write_text(json.dumps({'name': f'{app} · BSP', 'short_name': app, 'start_url': './', 'scope': '../', 'display': 'standalone', 'background_color': '#f3f4f8', 'theme_color': '#14284b',
                                                      'icons': [{'src': 'icon-192.png', 'sizes': '192x192', 'type': 'image/png'}, {'src': 'icon-512.png', 'sizes': '512x512', 'type': 'image/png'}]}, indent=1))
        hh = hashlib.sha1((body + json.dumps(files)).encode()).hexdigest()[:12]
        (d / 'sw.js').write_text(f"""// Offline copy of the {name} menu. The page is always fetched fresh when there is internet, so new workbooks appear.
const CACHE = 'dt-{k}-{hh}';
const FILES = {json.dumps(sorted(set(files)))};
self.addEventListener('install', (e) => {{ e.waitUntil(caches.open(CACHE).then((c) => Promise.all(FILES.map((f) => c.add(f).catch(() => {{}})))).then(() => self.skipWaiting())); }});
self.addEventListener('activate', (e) => {{ e.waitUntil(caches.keys().then((ks) => Promise.all(ks.filter((x) => x.startsWith('dt-{k}-') && x !== CACHE).map((x) => caches.delete(x)))).then(() => self.clients.claim())); }});
self.addEventListener('fetch', (e) => {{
  const r = e.request; if (r.method !== 'GET') return;
  if (r.mode === 'navigate') {{ e.respondWith(fetch(r).then((res) => {{ const cp = res.clone(); caches.open(CACHE).then((c) => c.put('./', cp)); return res; }}).catch(() => caches.match('./'))); return; }}
  e.respondWith(caches.match(r, {{ ignoreVary: true }}).then((hit) => hit || fetch(r)));
}});
""")

    # the home page: four doors
    doors = ''
    for k, name, short, sub, col, fg, groups in STAGE_APPS:
        items = flat(groups)
        thumbs = ''.join(f'<img src="book-kit/icons/{i}-192.png" alt="">' if isinstance(i, str) else f'<i>{E(i[2][0])}</i>' for i in items[:7])
        more = f'<em>+{len(items) - 7}</em>' if len(items) > 7 else ''
        lines = ''.join(f'<li><b>{E(h)}</b> {E(", ".join(WB[i][1] if isinstance(i, str) else i[2] for i in its[:3]))}{" and more" if len(its) > 3 else ""}</li>' for h, _, its in groups) if len(groups) > 1 else ''.join(f'<li>{E(WB[i][1])}: {E(WB[i][3])}</li>' for i in items)
        doors += (f'<a class="door" href="{k}/" style="--c:{col};--f:{fg}"><span class="dh"><b>{E(name)}</b><small>{E(sub)}</small><u>{len(items)} {"app" if len(items) == 1 else "apps"} ›</u></span>'
                  f'<span class="db"><span class="th">{thumbs}{more}</span><ul>{lines}</ul></span></a>')
    (HOME / 'index.html').write_text(head('Design & Technology', '') + f'''<header><div class="in"><span class="brand">THE BRITISH SCHOOL OF PARIS</span><nav><b>Design &amp; Technology</b></nav></div></header>
<main>
<div class="top"><div><h1>Design &amp; Technology</h1><p class="sub">Workbooks, revision guides and tools for your iPad. Choose where you are.</p></div></div>
<div class="doorgrid">{doors}</div>
<div class="steps"><div><b>1</b><span>Choose your key stage.</span></div><div><b>2</b><span>Add it to your Home Screen for one icon that opens everything, or open a single workbook and add just that.</span></div><div><b>3</b><span>Always open your work from that icon. It is saved on your iPad and works without Wi-Fi.</span></div></div>
</main>
{foot}
</body></html>
''')


def main():
    data = json.loads((HOME / 'data.json').read_text())
    topics = data['topics']
    by_code = {c: t for t in topics for c in t['codes']}

    # landing: four doors (Tools, KS3, KS4, KS5), each an installable page. The teacher pages stay at teacher/ but nothing links to them.
    stage_apps()
    # the old student page now just sends people to the home page
    (HOME / 'student').mkdir(exist_ok=True)
    (HOME / 'student/index.html').write_text('<!doctype html><meta charset="utf-8"><meta name="robots" content="noindex"><title>BSP Design &amp; Technology</title>'
                                             '<meta http-equiv="refresh" content="0;url=../"><a href="../">Go to the home page</a>\n')

    # teacher: subjects
    page('teacher/index.html', 'Teachers', [('Home', '')], '''
<h1>Choose a subject</h1>
<div class="subjects"><a class="subj" href="dt/"><span class="ic">🛠️</span><b>Design &amp; Technology</b><small>KS3, GCSE (AQA 8552) and A level</small></a></div>''', 1)

    # teacher: DT
    b = ['<h1>Design &amp; Technology</h1>',
         '<div class="tabs">' + ''.join(f'<a href="#{k}">{E(n)}</a>' for k, n, _ in STAGES) + '</div>',
         '<section id="ks3"><h2>Key Stage 3</h2><p class="sub">Years 7 to 9</p><div class="wbs">' + wb_card('ks3-electronics', '../../') + wb_card('circuit-build', '../../') + wb_card('tin-can-lamp', '../../') + '</div><p class="soon">More KS3 projects to come.</p></section>',
         '<section id="ks4"><h2>Key Stage 4 · GCSE</h2><p class="sub">AQA Design &amp; Technology 8552. Each topic has a taught lesson (board page and notes sheet), an application lesson (PowerPoint and print pack) and links to the student workbooks.</p><div class="wbs" style="margin-bottom:6px">' + wb_card('gcse-revision', '../../', 'Paper 1 revision app · a booklet per spec section, self-check, revision list to email') + '</div>']
    for code, name, rows in data['spec']:
        b.append(f'<h3><span class="code">{code}</span>{E(name)}</h3><div class="spec">')
        for c, t in rows:
            tp = by_code.get(c)
            if tp:
                also = [x for x in tp['codes'] if x != c]
                extra = f'<small>Taught together with {", ".join(also)}</small>' if also else f'<small>{E(tp["app"])}</small>'
                b.append(f'<a class="row" href="gcse/{tp["slug"]}/"><span class="code">{c}</span><span class="t"><b>{E(t)}</b>{extra}</span><span class="go">›</span></a>')
            else:
                b.append(f'<div class="row off"><span class="code">{c}</span><span class="t"><b>{E(t)}</b><small>Coming soon</small></span></div>')
        b.append('</div>')
    b.append('<h3><span class="code">NEA</span>Non-exam assessment</h3><div class="spec">'
             + ''.join(f'<a class="row" href="nea/gcse-{k}.html"><span class="code">{k.upper()}</span><span class="t"><b>{E(t)}</b><small>Stage introduction slides</small></span><span class="go">›</span></a>' for k, t in NEA_GCSE)
             + '</div><div class="wbs" style="margin-top:12px">' + wb_card('nea-practice', '../../', 'Practice run workbook, sections A to F') + '</div></section>')
    b.append('<section id="ks5"><h2>Key Stage 5 · A level</h2><p class="sub">Edexcel Design &amp; Technology (Product Design)</p>'
             '<h3><span class="code">NEA</span>9DT0/02 Independent design and make project</h3><div class="spec">'
             + ''.join(f'<a class="row" href="nea/alevel-g{n}.html"><span class="code">Grid {n}</span><span class="t"><b>{E(t)}</b><small>Stage introduction slides</small></span><span class="go">›</span></a>' for n, t in NEA_ALEVEL)
             + '</div><div class="wbs" style="margin-top:12px">' + wb_card('nea-alevel', '../../', 'NEA practice workbook') + wb_card('grooved-pine', '../../', 'Y12 project booklet · grids 1–4, with hints') + wb_card('critical-path', '../../', 'Y13 revision · topic 12.2, uses your own NEA') + wb_card('alevel-revision', '../../', 'Paper 1 revision app · topic booklets, self-check, revision list to email') + '</div>'
             '<div class="spec" style="margin-top:12px"><a class="row" href="self-check-tally.html"><span class="code">Tally</span><span class="t"><b>Self-check tally</b><small>Paste the students\' emailed lists to see which topics the class finds hardest</small></span><span class="go">›</span></a></div>' + '<p class="soon">More A level resources to come.</p></section>')
    b.append('<section id="tools"><h2>Tools</h2><p class="sub">Small apps that run on the iPad or a computer. Nothing is uploaded and no AI is used.</p><div class="wbs">' + wb_card('heic-to-jpeg', '../../', 'Turn HEIC photos into ordinary JPEGs') + wb_card('drawing-to-svg', '../../', 'Black and red pen drawing to SVG for the laser or vinyl cutter') + '</div></section>')
    b.append('<section id="dev"><h2>In development</h2><p class="sub">New things being tried out before they join the main site.</p><h3>Year group apps</h3><p class="sub">One app per year. Students add it to their Home Screen once, then open every workbook from inside it. Send them the link on Showbie.</p><div class="spec">'
             + ''.join('<a class="row" href="../../y%d/"><span class="code">Y%d</span><span class="t"><b>Year %d app</b><small>https://dt.bsphosted.fr/y%d/ · %s</small></span></a>' % (y, y, y, y, E(', '.join(year_titles(items)))) for y, items in YEARS.items()) + '</div><h3>Test bench</h3><div class="spec"><a class="row" href="../../test/"><span class="code">Test</span><span class="t"><b>Test bench</b><small>Levers and linkages lab, and other experiments</small></span></a></div></section>')
    b.append('<section id="one-off"><h2>One-off lessons</h2><p class="sub">Single lessons and design tasks that are not part of a unit, kept here to use again.</p><div class="spec"><a class="row" href="one-off/"><span class="code">%d</span><span class="t"><b>One-off lessons</b><small>%s</small></span></a></div></section>' % (len(ONE_OFFS), E(', '.join(o[1] for o in ONE_OFFS))))
    page('teacher/dt/index.html', 'Design & Technology', [('Home', ''), ('Teachers', 'teacher/')], ''.join(b), 2)
    # teacher: one-off lessons (student pages that are not on the home page; the teacher shares the link)
    oo = ['<h1>One-off lessons</h1><p class="sub">Single lessons and design tasks, kept here to use again. These pages are not on the students\' home page: give the class the link, for example in Showbie.</p>']
    for f, t, who, mins, what, notes in ONE_OFFS:
        head = '<section><h2>%s</h2><p class="sub">%s · %s</p><p>%s</p>' % (E(t), E(who), E(mins), E(what))
        how = '<p style="margin:14px 0 4px"><b>How it runs</b></p><ul style="margin:0;padding-left:22px">' + ''.join('<li>%s</li>' % E(n) for n in notes) + '</ul></section>'
        if f.startswith('board:'):   # a page for the board, kept in teacher/dt/one-off/<name>/
            oo.append(head + '<div class="spec"><a class="row" href="%s/"><span class="code">Board</span><span class="t"><b>Open the board page</b><small>Opens full screen for the projector</small></span></a></div>' % E(f[6:]) + how)
            continue
        if f.startswith('page:'):    # a plain page at the top of the site, with files to print
            n = f[5:]; url = 'https://dt.bsphosted.fr/%s/' % n
            rows = '<a class="row" href="../../../%s/"><span class="code">Page</span><span class="t"><b>%s</b><small>For iPads or the board</small></span></a>' % (E(n), PAGE_OPEN.get(n, 'Open the animated instructions'))
            rows += ''.join('<a class="row" href="../../../%s/%s"><span class="code">PDF</span><span class="t"><b>%s</b><small>Print at 100%% on thin card</small></span></a>' % (E(n), E(fn), E(lab)) for fn, lab in PAGE_FILES.get(n, []))
            oo.append(head + '<div class="spec">%s</div>' % rows
                      + '<p style="margin:14px 0 4px"><b>Link for students</b></p><p style="display:flex;gap:10px;align-items:center;flex-wrap:wrap;margin:0"><code style="background:#fff;border:1px solid rgba(0,0,0,.15);border-radius:8px;padding:8px 10px;font-size:15px;word-break:break-all">%s</code>'
                        '<button type="button" data-copy="%s" style="font:600 14px inherit;border:0;border-radius:8px;padding:9px 14px;background:#1e5c3a;color:#fff;cursor:pointer">Copy link</button></p>' % (E(url), E(url)) + how)
            continue
        url = 'https://dt.bsphosted.fr/%s/ipad/' % f
        oo.append(head + '<div class="wbs">%s</div>' % wb_card(f, '../../../', 'Open the student page')
                  + '<p style="margin:14px 0 4px"><b>Link for students</b></p><p style="display:flex;gap:10px;align-items:center;flex-wrap:wrap;margin:0"><code style="background:#fff;border:1px solid rgba(0,0,0,.15);border-radius:8px;padding:8px 10px;font-size:15px;word-break:break-all">%s</code>'
                    '<button type="button" data-copy="%s" style="font:600 14px inherit;border:0;border-radius:8px;padding:9px 14px;background:#1e5c3a;color:#fff;cursor:pointer">Copy link</button></p>' % (E(url), E(url)) + how)
    oo.append("<script>document.addEventListener('click',function(e){var b=e.target.closest('[data-copy]');if(!b)return;var u=b.getAttribute('data-copy');function ok(){b.textContent='Copied';setTimeout(function(){b.textContent='Copy link'},1800)}"
              "if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(u).then(ok,function(){b.textContent='Select the link and copy it'})}else{b.textContent='Select the link and copy it'}});</script>")
    page('teacher/dt/one-off/index.html', 'One-off lessons', [('Home', ''), ('Teachers', 'teacher/'), ('Design & Technology', 'teacher/dt/')], ''.join(oo), 3)

    year_apps()

    # teacher: self-check tally (adds up students' emailed revision lists; nothing stored)
    import re
    tpl = (ROOT / 'alevel-revision/src/spec.js').read_text()
    spec = [[c, t, int(n)] for n, c, t in re.findall(r"^ \['\w+', (\d+), '([^']+)', '([^']+)'", tpl, re.M)]
    stopics = {int(k): v for k, v in re.findall(r"(\d+): '([^']+)'", re.search(r"const TOPICS = \{(.*?)\};", tpl).group(1))}
    assert len(spec) == 44, len(spec)
    tally = (ROOT / 'book-kit/tools/tally_page.html').read_text().replace('/*SPEC*/', json.dumps(spec, ensure_ascii=False)).replace('/*TOPICS*/', json.dumps(stopics, ensure_ascii=False))
    page('teacher/dt/self-check-tally.html', 'Self-check tally', [('Home', ''), ('Teachers', 'teacher/'), ('Design & Technology', 'teacher/dt/')], tally, 2)

    # teacher: one page per GCSE topic
    titles = {c: t for _, _, rows in data['spec'] for c, t in rows}
    for tp in topics:
        f = tp['files']
        codes = ' · '.join(tp['codes'])
        covers = ''.join(f'<li><span class="code">{c}</span>{E(titles[c])}</li>' for c in tp['codes'])
        wbs = ''.join(wb_card(w, '../../../../') for w in tp['workbooks'])
        body = f'''
<p class="kicker">AQA GCSE D&amp;T 8552 · {codes}</p><h1>{E(tp["title"])}</h1>
<ul class="covers">{covers}</ul>
<div class="parts">
 <div class="part"><span class="n">1</span><h2>Taught lesson</h2><p>Interactive board page: tap-to-reveal cards, predict-then-run lab tests and an exam question. Students fill in the notes sheet as you go.</p>
  <a class="btn" href="{f["lesson"]}">Open the board page</a><a class="btn ghost" href="{E(f["notes"])}">Notes sheet (PDF)</a></div>
 <div class="part"><span class="n">2</span><h2>Application lesson: {E(tp["app"])}</h2><p>{E(tp["appdesc"])} Solo work, self-marked in green pen from the answer slides.</p>
  <a class="btn" href="{E(f["deck"])}">PowerPoint</a><a class="btn ghost" href="{E(f["pack"])}">Print pack (PDF)</a>
  <p class="small">The print pack here has no answer key, and the Kahoot file is not on the site. Use your own copies of those.</p></div>
 {f'<div class="part"><span class="n">3</span><h2>Student workbooks</h2><p>iPad workbooks for this topic. Nothing is collected; students save pages as PDF for Showbie.</p><div class="wbs">{wbs}</div></div>' if wbs else ''}
</div>'''
        page(f'teacher/dt/gcse/{tp["slug"]}/index.html', tp['title'], [('Home', ''), ('Teachers', 'teacher/'), ('D&T', 'teacher/dt/')], body, 4)
    # browsers keep site.css for a long time, so every page asks for it by a name that changes whenever the file does
    import hashlib
    v = hashlib.sha1((HOME / 'site.css').read_bytes()).hexdigest()[:10]
    for f in list(HOME.rglob('*.html')) + list(HOME.rglob('sw.js')):
        t = f.read_text(); n = re.sub(r'site\.css(\?v=\w+)?"', f'site.css?v={v}"', t)
        if n != t: f.write_text(n)
    print(f'home pages built: {len(topics)} GCSE topics')


if __name__ == '__main__':
    main()
