from PIL import Image,ImageDraw,ImageFont
import os,urllib.request,json,math,random
def render(weeks,total):
 night='#111524';cream='#f1f4ff';lunar='#b7baff'
 a=Image.new('RGB',(1080,394),night);d=ImageDraw.Draw(a)
 def label(x,y,s,n,face='DejaVuSansMono.ttf',c=cream,anchor='lt'):
  d.text((x,y),s,c,font=ImageFont.truetype(face,n),anchor=anchor)
 label(44,35,'Contribution skyline',36,'DejaVuSerif-Bold.ttf')
 label(1036,47,total,20,c=lunar,anchor='rt')
 label(45,348,'PAST 12 MONTHS',18)
 label(796,348,'LESS',17)
 colors=[('#323a57','#222941','#191f34'),('#666fce','#424ca1','#32397a'),('#8796ff','#606cda','#4854ae'),('#a6c2ff','#819bea','#586bc6'),('#d5edff','#9dbcf9','#788cdc')]
 for j,c in enumerate(colors):d.rectangle((854+24*j,347,871+24*j,364),c[0])
 label(987,348,'MORE',17)
 rng=random.Random(39)
 for g in range(85):
  x=rng.randrange(35,1040);y=rng.randrange(94,190);d.point((x,y),'#8993b2')
  if g%12==0:
   d.line((x-2,y,x+2,y),'#7586a8');d.line((x,y-2,x,y+2),'#7586a8')
 cells=[]
 for j,w in enumerate(weeks):
  for day in w['contributionDays']:
   k=['NONE','FIRST_QUARTILE','SECOND_QUARTILE','THIRD_QUARTILE','FOURTH_QUARTILE'].index(day['contributionLevel'])
   row=day['weekday'];x=114+round(901*j/(len(weeks)-1))-10*row;y=218+14*row
   cells.append((row,x,y,k,j))
 frames=[]
 for step in range(72):
  f=(step+42)%72
  b=a.copy();p=ImageDraw.Draw(b)
  ship=round(-65+1210*f/71);sy=119+round(9*math.sin(f*.25))
  for row,x,y,k,j in sorted(cells):
   h=[5,15,28,44,63][k];light=math.exp(-((ship-x-row*10)/33)**2)
   h+=round(light*(8 if k else 4))
   top,front,side=colors[k]
   if light>.25:
    top=('#91b5ff' if not k else '#f5fbff') if light>.68 else ('#526698' if not k else '#bdd7ff')
   z=y-h
   p.polygon([(x-8,z+11),(x+7,z+11),(x+7,y+11),(x-8,y+11)],front)
   p.polygon([(x+7,z+11),(x+15,z),(x+15,y),(x+7,y+11)],side)
   p.polygon([(x,z),(x+15,z),(x+7,z+11),(x-8,z+11)],top)
   if k:p.line((x-8,z+11,x+7,z+11),'#c1d9ff')
  for v in range(1,14):
   x=ship-20-v*6;p.rectangle((x,sy-1,x+3,sy+1),'#a69ffa' if v<6 else '#6364a1')
  p.polygon([(ship-14,sy-5),(ship-30-f%4*2,sy),(ship-14,sy+5)],'#dfdefe')
  p.polygon([(ship-17,sy-7),(ship-9,sy-7),(ship-9,sy-13),(ship,sy-13),(ship+8,sy-6),(ship+16,sy-6),(ship+23,sy),(ship+16,sy+6),(ship+4,sy+6),(ship-6,sy+13),(ship-15,sy+13),(ship-10,sy+5),(ship-17,sy+5)],cream)
  p.rectangle((ship-3,sy-5,ship+7,sy+1),'#545eb2');p.rectangle((ship-16,sy-6,ship-10,sy+5),'#a5adff')
  frames.append(b.quantize(128,dither=0))
 frames[0].save('activity.gif',save_all=True,append_images=frames[1:],duration=80,loop=0)
if __name__=='__main__':
 q='{user(login:"Ramdvd28"){contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{weekday contributionLevel}}}}}}'
 r=urllib.request.Request('https://api.github.com/graphql',data=json.dumps({'query':q}).encode(),headers={'Authorization':'Bearer '+os.environ['GH_TOKEN'],'Content-Type':'application/json'})
 with urllib.request.urlopen(r,timeout=30) as response:cal=json.load(response)['data']['user']['contributionsCollection']['contributionCalendar']
 render(cal['weeks'],f"{cal['totalContributions']:,} contributions")
