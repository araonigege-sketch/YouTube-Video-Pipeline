"""python3 tools/sheets.py <out> <segment...> : stacks build/sh/v<seg>.jpg into build/sh/<out>.jpg"""
import sys
from PIL import Image
im=[Image.open(f'build/sh/v{i}.jpg') for i in sys.argv[2:]]; w,h=im[0].size; o=Image.new('RGB',(w,h*len(im)))
for i,x in enumerate(im): o.paste(x,(0,h*i))
o.save(f'build/sh/{sys.argv[1]}.jpg',quality=88)
