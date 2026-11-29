# make app-beta from the live app (plus «/tmp/newapp» when testing a change): same code, its own hymns + data version.
# Only these keys are the beta's own; everything else (registration, فرص, favourites, sign-in) is SHARED with the live app on purpose.
import sys
src = sys.argv[1] if len(sys.argv) > 1 else 'app'
s = open(src + '/app.js', encoding='utf8').read()
def rep(a, b):
    global s
    assert s.count(a) == 1, a[:70]; s = s.replace(a, b)
for k in ('appv', 'dv', 'keys_seen', 'notes_seen', 'notes', 'ping', 'seen'):
    s = s.replace("'ssw_" + k + "'", "'sswb_" + k + "'")
rep("if (!n) { n = localStorage.getItem('ssw_reg') === '1' ? Math.min(967, H.length) : H.length; try", "if (!n) { n = H.length; /* BETA: no new-hymns popup */ try")
rep("s.src = 'data/bible.js';", "s.src = '../app/data/bible.js';")
rep("  lastCheck = Date.now();\n", "  lastCheck = Date.now(); return;   // BETA: test data only, no updates\n")
rep("fd.append('entry.523498647', (home ? 'home screen' : 'browser'));", "fd.append('entry.523498647', (home ? 'home screen' : 'browser') + ' (beta)');")
rep("async function syncBundled() {\n", "async function syncBundled() {\n  return;   // BETA: test data only\n")
open('app-beta/app.js', 'w', encoding='utf8').write(s)
h = open(src + '/index.html', encoding='utf8').read()
h = h.replace('<title>Brethren Sunday School Presenter</title>', '<title>BSSP beta</title>\n<meta name="robots" content="noindex">', 1)
h = h.replace('<meta name="apple-mobile-web-app-title" content="Brethren Sunday School Presenter">', '<meta name="apple-mobile-web-app-title" content="BSSP beta">', 1)
for f in ('topics', 'stories', 'keys'): h = h.replace(f'<script src="data/{f}.js"></script>', f'<script src="../app/data/{f}.js"></script>', 1)
import os
if os.path.exists('app-beta/kurasa.css'):   # a look being tried in the beta only
    h = h.replace('</head>', '<link rel="stylesheet" href="kurasa.css?v=' + str(int(os.path.getmtime('app-beta/kurasa.css'))) + '">\n</head>', 1)
open('app-beta/index.html', 'w', encoding='utf8').write(h)
print('beta made from', src)
