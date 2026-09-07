#!/usr/bin/env python3
"""Build the single-file version of the site (for Claude Artifacts or
any host that wants one file). Usage: python3 build.py [out.html]"""
import sys, os

here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, 'index.html')).read()
frag = src.split('<!-- ARTIFACT-START -->')[1].split('<!-- ARTIFACT-END -->')[0]
css = open(os.path.join(here, 'style.css')).read()
js = open(os.path.join(here, 'app.js')).read()
frag = frag.replace('<link rel="stylesheet" href="style.css">', '<style>\n' + css + '\n</style>')
frag = frag.replace('<script src="app.js"></script>', '<script>\n' + js + '\n</script>')
out = frag.strip() + '\n'
dest = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, 'dist-single.html')
open(dest, 'w').write(out)
print(dest, len(out), 'bytes')
