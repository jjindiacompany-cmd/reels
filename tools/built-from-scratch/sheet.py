import sys
from PIL import Image
fs=sys.argv[1:]; im=Image.new('RGB',(1080*len(fs),1920))
for i,f in enumerate(fs): im.paste(Image.open(f),(1080*i,0))
im.resize((540*len(fs),960)).save('sheet.png')
