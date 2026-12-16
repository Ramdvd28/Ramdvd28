import urllib.request,json,os
from collections import Counter
from PIL import Image, ImageDraw, ImageFont
def draw(count,langs=None):
 im=Image.new('RGB',(1080,187),'#111524');d=ImageDraw.Draw(im)
 def t(x,y,s,n,c='#f1f4ff'):
  d.text((x,y),s,font=ImageFont.truetype('DejaVuSansMono.ttf',n),fill=c,anchor='lt')
 t(44,30,'PUBLIC REPOS',19,'#b8c0da');t(43,78,str(count),54)
 d.line((256,25,256,148),'#343e5a',2)
 if langs:
  t(297,30,'PRIMARY LANGUAGE BY REPOSITORY',19,'#b8c0da')
  top=langs.most_common(4)
  if len(langs)>4:top.append(('Other',sum(langs.values())-sum(n for _,n in top)))
  x=297
  for i,(label,n) in enumerate(top):
   c=['#b1baff','#92ccff','#c9b1ff','#a6c2ff','#d8d9ff'][i];w=n*730/sum(langs.values())
   d.rectangle((x,70,x+w-2,85),c);x+=w
   t(297+i%3*249,103+30*(i//3),f'{label[:15]}  {n}',19,c)
 else:
  t(297,32,'FEATURED REPOSITORIES',19,'#b8c0da')
  t(297,86,'RepoPilot AI   /   OpsPilot AI   /   Aashray',25,'#b1baff')
 im.save('stats.png')
if __name__=='__main__':
 cursor=None;langs=Counter();count=0
 while True:
  q='query($after:String){ user(login:"Ramdvd28"){repositories(first:100,after:$after,privacy:PUBLIC,ownerAffiliations:[OWNER]){nodes{primaryLanguage{name}} pageInfo{endCursor hasNextPage}}}}'
  req=urllib.request.Request('https://api.github.com/graphql',data=json.dumps(dict(query=q,variables={'after':cursor})).encode(),headers={'Authorization':'Bearer '+os.environ['GH_TOKEN'],'Content-Type':'application/json'})
  with urllib.request.urlopen(req,timeout=30) as r:result=json.load(r)
  if result.get('errors'):raise RuntimeError(result['errors'])
  repos=result['data']['user']['repositories']
  count+=len(repos['nodes'])
  langs.update((r['primaryLanguage'] or {'name':'Unclassified'})['name'] for r in repos['nodes'])
  if not repos['pageInfo']['hasNextPage']:break
  cursor=repos['pageInfo']['endCursor']
 draw(count,langs)
