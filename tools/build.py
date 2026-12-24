"""Builds the installable copy of AbbaMetro into the repository root.
   python3 tools/build.py      (reads src/index.html, writes index.html and sw.js)"""
import hashlib, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
page = (root / 'src/index.html').read_text()
start = page.index('<link rel="stylesheet" href="https://fonts.googleapis.com')
end = page.index('>', start) + 1
head = '''<link rel="stylesheet" href="fonts/archivo.css">
<link rel="manifest" href="manifest.webmanifest">
<link rel="icon" href="icons/icon-192.png">
<link rel="apple-touch-icon" href="icons/apple-touch-icon.png">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="AbbaMetro">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<meta name="theme-color" content="#111111">
<meta name="description" content="Draw your own subway maps. Works offline.">'''
page = page[:start] + head + page[end:]
(root / 'index.html').write_text(page)
files = ['index.html', 'manifest.webmanifest'] + sorted(str(p.relative_to(root)) for d in ('fonts', 'icons', 'examples') for p in (root / d).iterdir() if p.suffix != '.txt')
sw = (root / 'src/sw.js').read_text()
stamp = hashlib.sha256(sw.encode() + b''.join((root / f).read_bytes() for f in files)).hexdigest()[:12]
(root / 'sw.js').write_text(sw.replace("'VERSION'", repr(stamp)).replace('[/*FILES*/]', repr(['./'] + files[1:])))
print('version', stamp, len(files), 'files')
