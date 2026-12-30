bg,fg,accent='#092e34','#faf4e1','#85e7ca'
title,head,sub,desc='CLINICQUEUE    /    DAY 15','12 appointments.','48 minutes saved.','Total waiting time across visitors in a two-hour simulation.'
from PIL import Image,ImageDraw,ImageFont
from matplotlib.font_manager import findfont,FontProperties
import csv
im=Image.new('RGB',(1200,1350),bg)
d=ImageDraw.Draw(im)
def text(x,y,s,size,color=fg,b=True):
 f=ImageFont.truetype(findfont(FontProperties(family='DejaVu Sans',weight='bold' if b else 'normal')),size)
 assert x+f.getlength(s)<1198,s
 d.text((x,y),s,font=f,fill=color)
text(65,56,title,27);text(892,56,'ADNAN ALAM',26)
text(59,145,head,78);text(59,245,sub,76,accent)
text(65,380,desc,32,fg,False)
rows=list(csv.DictReader(open('results.csv')))
for y,k,label,c in [(475,0,'Equal spacing','#f5b96a'),(790,8,'Shifted appointments',accent)]:
 v=[int(r['wait']) for r in rows if int(r['extra_minutes'])==k]
 text(66,y,label,36);text(842,y,f'{sum(v)} min total',35,c)
 for i,n in enumerate(v):
  x=69+i*89
  d.rectangle((x,y+224-n*11,x+63,y+228),c)
  text(x+11,y+181-n*11,str(n),28,c)
  text(x+15,y+238,str(i+1),21,fg,False)
text(65,1108,'Wait in minutes by visit number. Both plans end at minute 120.',29,fg,False)
d.line((65,1208,1135,1208),accent,2)
text(65,1247,'Synthetic visits   /   Fixed durations   /   AI-assisted analysis',27)
im.save('chart.png')
