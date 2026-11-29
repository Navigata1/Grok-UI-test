"""Copy every shared CSS block from editor-home/index.html (the source of truth) into workbench.css (dedented two
spaces) and into refused.html (same indentation) wherever that file carries the block. Scratch tool, not in the repo.
Usage: python3 sync.py [repo]   (default /home/user/video-editor). Prints what changed; exits 0."""
import re, sys
from pathlib import Path
REPO = Path(sys.argv[1] if len(sys.argv) > 1 else '/home/user/video-editor')
home = (REPO / 'editor-home/index.html').read_text()
names = re.findall(r"/\* ==== shared: ([a-z ]+?) \(", home)
def block(text, name, indent):
    return re.compile(re.escape(indent) + r"/\* ==== shared: " + re.escape(name) + r" .*?/\* ==== end shared: " + re.escape(name) + r" ==== \*/", re.S)
for target, dedent in (('editor-home/workbench.css', True), ('editor-home/refused.html', False)):
    path = REPO / target; text = path.read_text(); before = text
    for name in names:
        src = block(home, name, '  ').search(home)
        if not src: continue
        piece = src.group(0)
        if dedent: piece = '\n'.join(l[2:] if l.startswith('  ') else l for l in piece.split('\n'))
        pat = block(text, name, '' if dedent else '  ')
        if pat.search(text): text = pat.sub(lambda m: piece, text, count=1)
    if text != before: path.write_text(text); print('updated', target)
    else: print('unchanged', target)
