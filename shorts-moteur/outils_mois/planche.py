import sys, glob
from PIL import Image, ImageDraw
c=sys.argv[1]; fs=sorted(glob.glob(f'/home/claude/janvier/sortie/{c}/controle_*.png')); s=0.6; W,H=int(540*s),int(960*s); cols=5
rows=(len(fs)+cols-1)//cols; im=Image.new('RGB',(cols*W,rows*H),'black'); d=ImageDraw.Draw(im)
for i,f in enumerate(fs):
    t=Image.open(f).resize((W,H)); im.paste(t,((i%cols)*W,(i//cols)*H)); d.text(((i%cols)*W+5,(i//cols)*H+5),str(i),fill='yellow')
im.save(f'/tmp/claude-0/planche_{c}.png'); print(len(fs))
