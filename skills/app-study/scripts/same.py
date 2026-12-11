import sys
from PIL import Image, ImageChops
# same.py A.png B.png TOP: are the two screenshots alike below y=TOP (the panel)?
a,b=[Image.open(p).convert('L') for p in sys.argv[1:3]]; top=int(sys.argv[3])
box=(0,top,a.width,a.height-150)
d=ImageChops.difference(a.crop(box),b.crop(box)).point(lambda v:255 if v>40 else 0)
sys.exit(0 if sum(d.histogram()[255:])<0.01*d.width*d.height else 1)
