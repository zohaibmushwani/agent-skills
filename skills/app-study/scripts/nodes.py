import re, sys
s = open(sys.argv[1]).read()
for x in re.findall(r'<node [^>]*>', s):
    a = dict(re.findall(r'([\w-]+)="([^"]*)"', x))
    if a.get('text') or a.get('content-desc') or a.get('clickable') == 'true':
        print(('T ' if a.get('clickable') == 'true' else '  ') + a['bounds'], repr(a.get('text', '')), repr(a.get('content-desc', '')), a.get('class', '').split('.')[-1])
