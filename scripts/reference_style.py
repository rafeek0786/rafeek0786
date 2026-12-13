"""Reference-matched vector components. No runtime data is invented by artwork."""
from pathlib import Path
from html import escape
import json,math,re,copy,xml.etree.ElementTree as ET
ROOT=Path(__file__).resolve().parents[1];A=ROOT/'assets'
BG='#030B16';PANEL='#07192B';CYAN='#00D9FF';BLUE='#008CFF';GOLD='#FFC928';WHITE='#F5F8FF';GREEN='#22E65C';PURPLE='#A855F7';ORANGE='#FF7828';TEAL='#00C9B7'
NS='{http://www.w3.org/2000/svg}'
DEFS='''<defs>
<linearGradient id="glass" x2=".25" y2="1"><stop stop-color="#175c82"/><stop offset=".13" stop-color="#0c2940"/><stop offset=".5" stop-color="#020b15"/><stop offset="1" stop-color="#08314c"/></linearGradient>
<linearGradient id="silver" x2=".15" y2="1"><stop stop-color="#fff"/><stop offset=".45" stop-color="#f0f5ff"/><stop offset=".55" stop-color="#a6b4c8"/><stop offset="1" stop-color="#fff"/></linearGradient>
<linearGradient id="gold" x2=".15" y2="1"><stop stop-color="#fff3ab"/><stop offset=".35" stop-color="#ffe267"/><stop offset=".5" stop-color="#e9ad00"/><stop offset=".8" stop-color="#ffc928"/><stop offset="1" stop-color="#9e6200"/></linearGradient>
<linearGradient id="edge"><stop stop-color="#aeeeff"/><stop offset=".18" stop-color="#00d9ff"/><stop offset=".5" stop-color="#f5f8ff"/><stop offset=".8" stop-color="#008cff"/><stop offset="1" stop-color="#00d9ff"/></linearGradient>
<linearGradient id="waves"><stop stop-color="#ffae00"/><stop offset=".25" stop-color="#ffdb50"/><stop offset=".45" stop-color="#0076dd"/><stop offset=".7" stop-color="#00d9ff"/><stop offset="1" stop-color="#006acc"/></linearGradient>
<radialGradient id="sun"><stop stop-color="#fff5be"/><stop offset=".15" stop-color="#ffd457"/><stop offset=".4" stop-color="#ff9c35" stop-opacity=".8"/><stop offset="1" stop-color="#ff7a26" stop-opacity="0"/></radialGradient>
<radialGradient id="orb"><stop stop-color="#031525"/><stop offset=".7" stop-color="#03162b"/><stop offset=".95" stop-color="#0365a3"/><stop offset="1" stop-color="#00b6ff"/></radialGradient>
<radialGradient id="blue-aura"><stop stop-color="#00a8ff" stop-opacity=".6"/><stop offset="1" stop-color="#008cff" stop-opacity="0"/></radialGradient>
<radialGradient id="tint"><stop stop-color="#008cff" stop-opacity=".6"/><stop offset="1" stop-color="#008cff" stop-opacity="0"/></radialGradient>
<filter id="glow" x="-.5" y="-.5" width="2" height="2"><feGaussianBlur stdDeviation="3" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<filter id="light" x="-.8" y="-.8" width="2.6" height="2.6"><feGaussianBlur stdDeviation="7"/></filter>
</defs>'''
STYLE='''text{font-family:'Segoe UI',Arial,sans-serif} .headline{font-family:'Arial Black','Segoe UI',Arial,sans-serif;font-weight:900}.motion{animation:breathe 6s ease-in-out infinite}@keyframes breathe{50%{opacity:.55}}@media(prefers-reduced-motion:reduce){.motion{animation:none}}'''
def txt(x,y,value,size=20,color=WHITE,weight=400,extra=''):
 return f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" font-weight="{weight}" {extra}>{escape(str(value))}</text>'
def svg(w,h,body,title,desc='Reference-matched vector illustration; decorative analytics are not measured results.'):
 return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="title desc"><title id="title">{escape(title)}</title><desc id="desc">{escape(desc)}</desc><style>{STYLE}</style>{DEFS}<rect width="{w}" height="{h}" fill="{BG}"/>{body}</svg>'
def save(name,w,h,body,title,desc=None):
 p=A/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(svg(w,h,body,title,desc) if desc else svg(w,h,body,title),encoding='utf-8')
def panel(x,y,w,h,color=CYAN,r=14):
 return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="none" stroke="{color}" stroke-width="2" opacity=".65" filter="url(#glow)"/><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="url(#glass)" stroke="{color}" stroke-width="1.35"/><rect x="{x+1}" y="{y+1}" width="{w-2}" height="{h-2}" rx="{r-1}" fill="none" stroke="#d4f6ff" stroke-opacity=".7" stroke-width=".55"/><path d="M{x+r} {y+2}H{x+w-r}" stroke="{color}" opacity=".7" stroke-width="2" filter="url(#glow)"/>'
def heading(label,w=1024,symbol='code'):
 b=panel(4,5,w-8,43,CYAN,12)+f'<path d="M23 5H{min(w-30,330)}L{min(w-14,352)} 27L{min(w-30,330)} 48H23L5 27Z" fill="url(#glass)" stroke="url(#edge)" stroke-width="1.3"/>'
 return b+(icon('github',27,13,28,WHITE,prefix='heading-') if symbol=='github' else glyph(symbol,27,15,25,GOLD))+txt(70,35,label,24,WHITE,900)
def glyph(name,x,y,size=30,color=CYAN):
 shapes={
 'code':'<path d="M7 3L0 10L7 17M17 3L24 10L17 17M14 0L10 20"/>',
 'bars':'<path d="M2 20V13H6V20ZM10 20V7H14V20ZM18 20V1H22V20Z" fill="currentColor" stroke="none"/>',
 'layers':'<path d="M1 6L12 0L23 6L12 12ZM1 12L12 18L23 12M1 18L12 24L23 18"/>',
 'brain':'<path d="M11 22V3C8-3 3 1 4 5C-1 6-1 12 3 13C1 18 5 23 9 20M13 22V3C16-3 21 1 20 5C25 6 25 12 21 13C23 18 19 23 15 20M6 7L9 10M18 7L15 10M5 15L9 14M19 15L15 14"/>',
 'cap':'<path d="M0 7L12 1L24 7L12 13ZM5 10V17Q12 23 19 17V10M23 9V19"/>',
 'pin':'<path d="M12 23C9 18 3 13 3 9A9 9 0 0 1 21 9C21 13 15 18 12 23Z"/><circle cx="12" cy="9" r="3"/>',
 'target':'<circle cx="11" cy="13" r="10"/><circle cx="11" cy="13" r="6"/><path d="M11 13L20 4M18 2V6H22"/>',
 'calendar':'<rect x="1" y="3" width="22" height="19" rx="2"/><path d="M1 9H23M6 0V6M18 0V6M5 13H8M11 13H14M17 13H20M5 18H8M11 18H14"/>',
 'award':'<circle cx="12" cy="9" r="8"/><path d="M6 15L3 24L10 21L12 24L14 21L21 24L18 15M12 4L13.5 7H17L14 10L15 13L12 11L9 13L10 10L7 7H10.5Z"/>',
 'bolt':'<path d="M14 0L2 14H10L8 24L22 9H14Z" fill="currentColor" stroke="none"/>',
 'briefcase':'<rect x="0" y="6" width="24" height="16" rx="2"/><path d="M7 6V1H17V6M0 13H24M10 11V16H14V11"/>',
 'camera':'<rect x="1" y="5" width="22" height="17" rx="3"/><circle cx="12" cy="13" r="5"/><path d="M6 5L8 1H16L18 5"/>',
 'wave':'<path d="M1 9V15M5 5V19M9 1V23M13 7V17M17 3V21M21 8V16"/>',
 'chef':'<path d="M5 16C-2 13 0 4 6 5C7-1 17-1 18 5C24 3 28 13 20 16V23H5ZM5 18H20"/>',
 'database':'<ellipse cx="12" cy="4" rx="10" ry="4"/><path d="M2 4V19C2 25 22 25 22 19V4M2 11C2 17 22 17 22 11"/>',
 'star':'<path d="M12 0L15.5 8H24L17 14L20 23L12 18L4 23L7 14L0 8H8.5Z"/>',
 'rocket':'<path d="M7 17C6 10 14 0 23 0C23 9 15 18 8 17ZM7 11L1 11L0 18L7 16M12 17V23L5 24L7 17M4 20L1 23"/><circle cx="17" cy="6" r="3"/>'}
 return f'<g transform="translate({x} {y}) scale({size/24})" style="color:{color}" fill="none" stroke="{color}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{shapes.get(name,shapes["code"])}</g>'
def icon(name,x,y,size=38,color=None,prefix=''):
 if name=='sql':
  return f'<g transform="translate({x} {y}) scale({size/24})"><defs><linearGradient id="{prefix}sql-volume"><stop stop-color="#d79eff"/><stop offset=".5" stop-color="#a855f7"/><stop offset="1" stop-color="#6524a9"/></linearGradient></defs><path d="M2 4V19C2 25 22 25 22 19V4Z" fill="url(#{prefix}sql-volume)" stroke="#d7a6ff" stroke-width=".7"/><ellipse cx="12" cy="4" rx="10" ry="4" fill="#bb76fa" stroke="#edceff" stroke-width=".7"/><path d="M2 10C2 16 22 16 22 10M2 16C2 22 22 22 22 16" fill="none" stroke="#eed6ff" stroke-width=".65"/></g>'
 root=ET.fromstring((A/'vendor'/(name+'.svg')).read_text(encoding='utf-8'));view=root.get('viewBox','0 0 24 24');children=[]
 idmap={node.get('id'):f'{prefix}{name}-{node.get("id")}' for node in root.iter() if node.get('id')}
 for node in root.iter():
  for k,value in list(node.attrib.items()):
   if k=='id':node.set(k,idmap[value])
   else:
    for old,new in idmap.items():value=value.replace('url(#'+old+')','url(#'+new+')')
    node.set(k,value)
  if color and node.tag.split('}')[-1] in ('path','circle','rect','polygon','ellipse'):
   if node.get('fill')!='none':node.set('fill',color)
 for child in root:
  if child.tag.split('}')[-1] not in ('title','desc','metadata'):children.append(ET.tostring(child,encoding='unicode').replace('ns0:','').replace(':ns0',''))
 return f'<svg x="{x}" y="{y}" width="{size}" height="{size}" viewBox="{view}" fill="{color or WHITE}">'+''.join(children)+'</svg>'
def mr(x,y,s=1):
 return f'<g transform="translate({x} {y}) scale({s})"><path d="M12 54C-9 72-11 93 38 80L98 55" fill="none" stroke="url(#silver)" stroke-width="5"/><path d="M55 11C128-16 139 6 103 36" fill="none" stroke="url(#gold)" stroke-width="6"/>'+txt(0,72,'MR',61,'url(#silver)',900,'class="headline" font-style="italic"')+'</g>'
def land_path():
 data=json.loads((ROOT/'data/land-110m.geojson').read_text(encoding='utf-8'));paths=[];lon0=math.radians(55);lat0=math.radians(16)
 for feature in data['features']:
  geom=feature['geometry'];polygons=geom['coordinates'] if geom['type']=='MultiPolygon' else [geom['coordinates']]
  for polygon in polygons:
   for ring in polygon:
    points=[]
    for lon,lat,*_ in ring:
     la=math.radians(lat);lo=math.radians(lon)-lon0;visible=math.sin(lat0)*math.sin(la)+math.cos(lat0)*math.cos(la)*math.cos(lo)>=0
     if visible:points.append((math.cos(la)*math.sin(lo),-(math.cos(lat0)*math.sin(la)-math.sin(lat0)*math.cos(la)*math.cos(lo))))
     elif len(points)>2:paths.append('M'+'L'.join(f'{x*100:.2f},{y*100:.2f}' for x,y in points)+'Z');points=[]
     else:points=[]
    if len(points)>2:paths.append('M'+'L'.join(f'{x*100:.2f},{y*100:.2f}' for x,y in points)+'Z')
 return ''.join(paths)
def globe(cx,cy,r):
 b=f'<circle cx="{cx}" cy="{cy}" r="{r*1.25}" fill="url(#blue-aura)"/><circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#orb)" stroke="#00bdff" stroke-width="2" filter="url(#glow)"/>'
 b+=f'<circle cx="{cx}" cy="{cy}" r="{r*1.08}" fill="none" stroke="#00aaff" opacity=".5"/>'
 for ratio in (.28,.55,.8):
  b+=f'<ellipse cx="{cx}" cy="{cy}" rx="{r*ratio}" ry="{r}" fill="none" stroke="#0088c2" opacity=".55" stroke-width=".7"/><ellipse cx="{cx}" cy="{cy}" rx="{r}" ry="{r*ratio}" fill="none" stroke="#0088c2" opacity=".55" stroke-width=".7"/>'
 b+=f'<defs><pattern id="land-dots" width="1.8" height="1.8" patternUnits="userSpaceOnUse"><circle cx=".6" cy=".6" r=".42" fill="#00d9ff"/></pattern></defs><g transform="translate({cx} {cy}) scale({r/100})"><path d="{land_path()}" fill="url(#land-dots)" stroke="#00caff" stroke-width=".45"/></g>'
 return b

def laptop():
 b='<ellipse cx="835" cy="273" rx="179" ry="24" fill="#002f59" stroke="#00d9ff" stroke-width="2" filter="url(#glow)"/><ellipse cx="835" cy="273" rx="157" ry="16" fill="none" stroke="#bfefff" stroke-width="1.2"/><path d="M663 274Q670 303 806 295" fill="none" stroke="#ffc928" stroke-width="4" filter="url(#glow)"/>'
 b+='<g transform="matrix(1 -.15 -.2 1 787 94)"><rect width="218" height="154" rx="7" fill="#00101c" stroke="#e8f9ff" stroke-width="3" filter="url(#glow)"/><rect x="5" y="5" width="208" height="144" rx="3" fill="#030c18" stroke="#0099e0"/>'
 b+='<path d="M1 28V7Q1 1 8 1H75" fill="none" stroke="#ffc928" stroke-width="4" filter="url(#glow)"/>'
 b+=txt(12,18,'ANALYTICS / ILLUSTRATION',6,CYAN,700)
 for y in (28,36,44):b+=f'<path d="M12 {y}H66" stroke="#4f6987" stroke-width="1"/>'
 for y in (60,82,104,126):b+=f'<rect x="12" y="{y}" width="32" height="14" rx="2" fill="#0c2b42"/><path d="M49 {y+7}H75" stroke="#41647a"/>'
 b+='<path d="M85 113V40M85 113H151" stroke="#30577b" fill="none"/>'
 for i,height in enumerate((15,24,20,33,39,46,56)):
  b+=f'<rect x="{91+i*8}" y="{111-height}" width="5" height="{height}" fill="{CYAN if i<5 else GOLD}"/>'
 b+='<circle cx="181" cy="68" r="26" fill="none" stroke="#0b3b63" stroke-width="11"/><circle cx="181" cy="68" r="26" fill="none" stroke="#ffc928" stroke-width="11" stroke-dasharray="106 164" transform="rotate(-90 181 68)"/>'
 b+='<path d="M84 136L101 126L116 132L130 116L150 123L166 112L193 126L207 115" fill="none" stroke="#ffc928" stroke-width="2"/></g>'
 b+='<path d="M756 250L976 217L1016 254L792 284L689 267Z" fill="url(#glass)" stroke="#a6dcff" stroke-width="1.4"/><path d="M789 274L975 247L994 253L792 281L700 267" fill="none" stroke="#008cff" stroke-width="3" filter="url(#glow)"/>'
 for i in range(4):b+=f'<path d="M{762+i*5} {251+i*4}L{963+i*5} {222+i*5}" stroke="#3d6a8a" stroke-width="1"/>'
 return b

def mountains():
 b='<circle cx="65" cy="161" r="114" fill="url(#sun)"/><circle cx="65" cy="162" r="16" fill="#ffda65" filter="url(#light)"/><circle cx="65" cy="162" r="8" fill="#fff4bf"/>'
 b+='<path d="M0 159L27 121L42 137L66 116L108 158L132 134L177 185L211 152L273 212V298H0Z" fill="#143452" stroke="#4c6685" stroke-width=".6"/>'
 facets=[('27,121 11,176 0,178','#224a70'),('27,121 35,160 58,192','#0b2140'),('66,116 46,180 83,162','#244e75'),('66,116 83,162 108,158','#102a4b'),('132,134 111,182 151,176','#31516b'),('132,134 151,176 177,185','#0d294a'),('211,152 181,202 238,195','#24435c'),('27,121 22,143 16,141','#b3cadc'),('66,116 57,139 61,131 71,137 70,125 82,135','#b4c5d2'),('132,134 121,155 130,149 142,156','#829aaa')]
 for points,color in facets:b+=f'<polygon points="{points}" fill="{color}"/>'
 for i in range(30):
  yy=165+i*2.6;d=f'M0 {yy:.1f}Q{50+i%4*14} {yy-25:.1f} {116+i%5*5} {yy+9:.1f}T245 {yy+29:.1f}'
  b+=f'<path d="{d}" fill="none" stroke="{"#5b7896" if i%3 else "#56728a"}" stroke-width=".45" opacity=".28"/>'
 b+='<path d="M0 211L35 173L65 194L96 169L152 215L177 201L247 265V298H0Z" fill="#09233c" opacity=".8"/>'
 for layer in range(3):
  for i in range(22):
   x=i*10-7+(layer%2)*4;h=20+(i*13+layer*5)%32;yy=263+layer*11-h
   pts=[(x,yy),(x-3,yy+9),(x-1,yy+9),(x-7,yy+20),(x-3,yy+20),(x-10,yy+h-5),(x-2,yy+h-5),(x-2,yy+h+8),(x+2,yy+h+8),(x+2,yy+h-5),(x+10,yy+h-5),(x+3,yy+20),(x+7,yy+20),(x+1,yy+9),(x+3,yy+9)]
   b+=f'<polygon points="'+ ' '.join(f'{xx:.1f},{y:.1f}' for xx,y in pts)+f'" fill="{["#0b2135","#031422","#010a11"][layer]}"/>'
 return b

def hero(mobile=False):
 # The narrow variant keeps the same scene, color system and hierarchy.
 if mobile:
  b='<g transform="translate(0 0)">'+mountains()+'</g>'+globe(520,177,122)
  b+=mr(27,12,.7)+txt(145,43,'RAFEEK | INTELLIGENCE OS',24,GOLD,800)+txt(145,70,'Aspiring AI/ML Engineer | Data Analyst | B.Sc. AIML Student',13,WHITE,600)
  b+=txt(38,142,'MOHAMMED',55,'url(#silver)',900,'class="headline" font-style="italic"')+txt(79,207,'RAFEEK',78,'url(#gold)',900,'class="headline" font-style="italic"')
  b+='<g transform="translate(-370 115) scale(.97)">'+laptop()+'</g>'
  labels=[('bars','AI/ML Engineer'),('brain','Data Analyst'),('code','B.Sc. AIML Student')]
  for i,(symbol,label) in enumerate(labels):
   x=23+i*205;b+=panel(x,424,194,38,CYAN,18)+glyph(symbol,x+12,432,21,GOLD if i==0 else CYAN)+txt(x+40,448,label,16,WHITE,700)
  b+=txt(25,504,'“',48,GOLD,900)+txt(62,498,'Final-year B.Sc. Artificial Intelligence',23)+txt(62,531,'& Machine Learning student, building',23)+txt(62,564,'practical, data-driven applications.',23)
  save('hero-mobile.svg',640,600,b,'RAFEEK | INTELLIGENCE OS — Mohammed Rafeek','Reference-styled mountain sunrise, globe and illustrative laptop. Analytics drawings are artwork, not actual application measurements.')
 else:
  b=mountains()+globe(834,111,157)+mr(57,2,.95)
  b+=txt(222,34,'RAFEEK',27,WHITE,800)+txt(346,34,'|',27,WHITE,400)+txt(370,34,'INTELLIGENCE OS',27,GOLD,800,'letter-spacing="1"')+txt(220,60,'Aspiring AI/ML Engineer | Data Analyst | B.Sc. AIML Student',12.5,WHITE,600,'letter-spacing="0"')
  b+=txt(181,115,'MOHAMMED',46,'url(#silver)',900,'class="headline" font-style="italic"')+txt(278,169,'RAFEEK',68,'url(#gold)',900,'class="headline" font-style="italic"')+laptop()
  for x,w,symbol,label in [(161,179,'bars','AI/ML Engineer'),(348,161,'brain','Data Analyst'),(517,164,'code','B.Sc. AIML Student')]:
   b+=panel(x,183,w,33,CYAN,16)+glyph(symbol,x+13,190,19,GOLD if symbol=='bars' else CYAN)+txt(x+42,204,label,13,WHITE,700)
  b+=txt(134,255,'“',46,GOLD,900)+txt(178,241,'Final-year B.Sc. Artificial Intelligence & Machine Learning student',15)+txt(178,260,'passionate about data analytics, machine learning and building',15)+txt(178,279,'practical, data-driven applications that solve real-world problems.',15)
  save('hero.svg',1024,296,b,'RAFEEK | INTELLIGENCE OS — Mohammed Rafeek','Vector recreation of the approved hero composition. The laptop analytics are decorative identity artwork, not a screenshot or model output.')

def identity(mobile=False):
 w,h=(640,216) if mobile else (1024,68);b=panel(12,4,w-24,h-8,CYAN,13)
 cards=[('cap','B.Sc. AIML','Final Year'),('pin','Nehru Arts & Science','College, Coimbatore'),('target','Focus','Data Analytics | AI | ML'),('calendar','Goal','AI/ML & Data Analytics Career')]
 for i,(symbol,a,c) in enumerate(cards):
  x,y,cw=(22+(i%2)*306,18+(i//2)*98,294) if mobile else (29+i*250,15,239)
  if not mobile and i:b+=f'<path d="M{x-12} 12V57" stroke="#2c4c61"/>'
  b+=glyph(symbol,x+8,y+6,37,GOLD if i>1 else CYAN)+txt(x+60,y+20,a,18 if mobile else 17,WHITE,700)+txt(x+60,y+43,c,((14 if mobile else 12) if i==3 else 16),WHITE)
 save('identity-strip'+('-mobile' if mobile else '')+'.svg',w,h,b,'Education, college, data focus and 2027 career target')

def stats_strip(data,mobile=False):
 w,h=(640,250) if mobile else (1024,70);b=panel(12,5,w-24,h-10,CYAN,14)
 cells=[('code','6','Projects',CYAN),('layers','2','Internships',GOLD),('award','Continuous','Learning',GOLD),('github',str(data.get('public_repositories','—')),'Public repos',WHITE),('bars','Hands-on','Development',GOLD),('bolt','2027','Career Target',GOLD)]
 for i,(symbol,value,label,color) in enumerate(cells):
  x,y,cw=(25+(i%3)*200,26+(i//3)*110,190) if mobile else (30+i*165,18,157)
  if symbol=='github':b+=icon('github',x,y+4,35,WHITE,prefix='stats-')
  else:b+=glyph(symbol,x,y+4,35,color)
  b+=txt(x+46,y+20,value,19.5 if value=='Continuous' and not mobile else (21 if len(value)>2 else 27),WHITE,800)+txt(x+46,y+40,label,12 if not mobile else 15,WHITE)
  if not mobile and i<5:b+=f'<path d="M{x+cw} 18V54" stroke="#426079"/>'
 return svg(w,h,b,'Factual profile summary — six projects, two internships, continuous learning and observed public repository count')

TECH=[('python','Python',BLUE,'P'),('sql','SQL',PURPLE,'P'),('microsoftexcel','Excel','#0edd79','P'),('powerbi','Power BI',GOLD,'L'),('pandas','Pandas','#d149bc','T'),('numpy','NumPy','#087dfc','T'),('scikitlearn','scikit-learn',ORANGE,'T'),('opencv','OpenCV','#cf447e','T'),('react','React',CYAN,'T'),('fastapi','FastAPI',TEAL,'T'),('git','Git','#ef691d','T'),('github','GitHub','#d9e4f4','T'),('vscode','VS Code',BLUE,'T')]
def tech_cards(mobile=False):
 w,h=(640,1162) if mobile else (1024,245);b=panel(15,50,w-30,h-57,CYAN,18)+f'<path d="M{w-15} 68V{h-25}Q{w-15} {h-7} {w-33} {h-7}H33" fill="none" stroke="{GOLD}" stroke-width="1.4" filter="url(#glow)"/>'+heading('TECHNICAL SKILLS',w)
 if not mobile:b+=txt(586,34,'Learned, practiced and used in projects',16,WHITE,600)
 for i,(name,label,color,state) in enumerate(TECH):
  if mobile:x,y,cw,ch=26+(i%4)*151,70+(i//4)*162,137,146
  else:x,y,cw,ch=28+i*75,63,67,82
  if mobile and i==12:x=251
  grad='tile-'+name;b+=f'<defs><linearGradient id="{grad}" x2=".2" y2="1"><stop stop-color="{color}" stop-opacity=".62"/><stop offset=".55" stop-color="{BG}"/><stop offset="1" stop-color="{color}" stop-opacity=".19"/></linearGradient></defs><rect x="{x}" y="{y}" width="{cw}" height="{ch}" rx="11" data-technology="{name}" fill="url(#{grad})" stroke="{color}" stroke-width="1.2"/><path d="M{x+10} {y+2}H{x+cw-10}" stroke="{color}" stroke-width="2" filter="url(#glow)"/>'
  size=65 if mobile else 39
  tint=WHITE if name in ('github','pandas') else (GREEN if name=='microsoftexcel' else (GOLD if name=='powerbi' else None))
  b+=icon(name,x+(cw-size)/2,y+(16 if mobile else 8),size,tint,prefix='tech-')
  b+=txt(x+cw/2,y+(112 if mobile else 65),label,18 if mobile else (10 if name=='scikitlearn' else 12),WHITE,700,'text-anchor="middle"')
  b+=txt(x+cw/2,y+(134 if mobile else 77),{'P':'Practiced','T':'Project tech','L':'Planned'}[state] if mobile else state,13 if mobile else 8,WHITE,500,'text-anchor="middle"')
 categories=[('bars','Data Analysis & EDA','Practicing',GREEN),('brain','Machine Learning','Fundamentals',PURPLE),('code','Web Development','Project tech',CYAN),('camera','Computer Vision','Project tech',GOLD)]
 for i,(symbol,label,state,color) in enumerate(categories):
  x,y,cw,ch=(22,743+i*88,596,75) if mobile else (21+i*249,160,238,59)
  b+=panel(x,y,cw,ch,color,12)+glyph(symbol,x+12,y+15,28,color)+txt(x+49,y+24,label,22 if mobile else 13,WHITE,700)+txt(x+49,y+(51 if mobile else 45),state,18 if mobile else 12,WHITE)
  b+=f'<path d="M{x+49} {y+ch-9}H{x+cw-15}" stroke="{color}" stroke-width="4" stroke-linecap="round" filter="url(#glow)"/>'
 b+=txt(22,h-12,'P: personally practiced · T: project technology · L: planned learning. No proficiency scores.',15 if mobile else 12,WHITE)
 save('technical-skills'+('-mobile' if mobile else '')+'.svg',w,h,b,'Thirteen equally sized technology cards; practiced, project and planned-learning categories. Power BI is planned learning.')

PROJECTS=[('churnguard','ChurnGuard AI','Customer Churn Analysis & Retention Intelligence',GREEN,'bars',['Data Analytics','Machine Learning','Business Insights']),('marketmind','MarketMind AI','Small Business Sales Intelligence Platform',BLUE,'bars',['Sales Analytics','Forecasting','Reports']),('presence','Presence','AI Face Recognition Attendance System',PURPLE,'calendar',['Consent','Local processing','Attendance']),('vector','Vector Vision','Human Detection System',ORANGE,'camera',['Computer Vision','CPU inference','Evidence']),('jarvis','JARVIS','AI Voice Assistant','#db52d8','wave',['Local model','Offline speech','Guarded actions']),('recipe','Recipe Card Finder','Recipe organization & ingredient search',GOLD,'chef',['Recipes','SQLite','Rule-based matching'])]
def cover(project,mobile=False):
 slug,name,subtitle,color,symbol,tags=project;w,h=(640,204) if mobile else (1024,116);b=panel(7,5,w-14,h-10,CYAN,19)
 b+=panel(24,22,65,65,color,12)+glyph(symbol,35,33,43,color)
 b+=(f'<text xml:space="preserve" x="104" y="52" font-size="{31 if mobile else 34}" fill="{WHITE}" font-weight="800">{escape(name[:-2])}<tspan fill="{GOLD}">AI</tspan></text>' if name.endswith(' AI') else txt(104,52,name,31 if mobile else 34,WHITE,800))+txt(104,80,subtitle,19 if mobile else 17,WHITE)
 for i,tag in enumerate(tags):
  ww=len(tag)*6.6+18
  x=24+sum(len(t)*6.6+26 for t in tags[:i]) if mobile else 611+sum(len(t)*6.2+25 for t in tags[:i])
  if not mobile:ww=len(tag)*6.2+17
  b+=panel(x,118 if mobile else 23,ww,28,color if i==0 else (PURPLE if i==1 else BLUE),13)+txt(x+ww/2,137 if mobile else 42,tag,12,WHITE,600,'text-anchor="middle"')
 if mobile:b+=txt(25,180,'Genuine application screenshot & source evidence below',16,WHITE)
 save('projects/'+slug+('-mobile' if mobile else '')+'.svg',w,h,b,name+' — reference-styled project header', 'Project identity artwork only. Genuine application screenshots and unchanged project information follow separately.')
 b=panel(4,4,316,52,GOLD if slug=='churnguard' else CYAN,13)+glyph(symbol,18,16,26,GOLD if slug=='churnguard' else WHITE)+txt(57,37,name,20,WHITE,700)+txt(293,37,'›',27,GOLD,700)
 save('projects/nav-'+slug+'.svg',324,60,b,'Navigate to '+name)

def milestones(mobile=False):
 w,h=(640,1120) if mobile else (1024,218);b=''
 x,y,ww=(10,5,326) if not mobile else (12,8,616)
 b+=panel(x,y,ww,199 if not mobile else 287,CYAN,18)+glyph('briefcase',x+20,y+12,25,GOLD)+txt(x+60,y+32,'INTERNSHIP EXPERIENCE',21 if not mobile else 27,WHITE,800)
 for i,(name,line,location) in enumerate([('NoviTech R&D','One-month internship','Coimbatore'),('Infosys Springboard','Two-month virtual internship','')]):
  yy=y+(58+i*70 if not mobile else 65+i*105);xx=x+18
  b+=f'<rect x="{xx}" y="{yy}" width="48" height="48" rx="9" fill="#f4f9ff"/>'
  if i:b+=icon('infosys',xx+4,yy+4,40,'#1669dd',prefix='company-')
  else:b+=txt(xx+8,yy+36,'N',38,'#00bfaf',900)
  b+=txt(xx+62,yy+13,name,16 if not mobile else 23,WHITE,700)+txt(xx+62,yy+34,'Two-month virtual' if i and not mobile else line,13 if not mobile else 20,WHITE)
  if i and not mobile:b+=txt(xx+62,yy+51,'internship',12,WHITE)
  if location:b+=txt(xx+62,yy+51,'('+location+')',12 if not mobile else 18,WHITE)
  badge= '1 month' if i==0 else '2 months';bx=x+ww-(78 if not mobile else 110)
  b+=panel(bx,yy+11,66 if not mobile else 92,25,GREEN,12)+txt(bx+(33 if not mobile else 46),yy+28,badge,12 if not mobile else 16,WHITE,600,'text-anchor="middle"')
 x,y,ww=(350,5,284) if not mobile else (12,316,616)
 b+=panel(x,y,ww,199 if not mobile else 348,CYAN,18)+glyph('award',x+18,y+11,26,GOLD)+(txt(x+54,y+32,'Certifications & Continuous Learning',27,WHITE,800) if mobile else txt(x+54,y+19,'Certifications &',15,WHITE,800)+txt(x+54,y+38,'Continuous Learning',15,WHITE,800))
 for i,(name,label,color) in enumerate([('python','Python practice',CYAN),('sql','SQL practice',PURPLE)]):
  cw,ch=(118,126) if not mobile else (274,240);xx=x+16+i*(cw+12);yy=y+52
  b+=panel(xx,yy,cw,ch,color,15)+icon(name,xx+(cw-(48 if not mobile else 85))/2,yy+12 if not mobile else yy+28,48 if not mobile else 85,None,prefix='credential-')
  b+=txt(xx+cw/2,yy+(86 if not mobile else 150),label,16 if not mobile else 24,WHITE,700,'text-anchor="middle"')+txt(xx+cw/2,yy+(110 if not mobile else 190),'Fundamentals',12 if not mobile else 21,GOLD,500,'text-anchor="middle"')
 b+=txt(x+16,y+(193 if not mobile else 327),'Foundations · ongoing learning.',12 if not mobile else 18,WHITE)
 x,y,ww=(648,5,366) if not mobile else (12,690,616)
 b+=panel(x,y,ww,199 if not mobile else 410,CYAN,18)+glyph('rocket',x+18,y+10,26,GOLD)+txt(x+54,y+32,'CAREER ROADMAP',23 if not mobile else 27,WHITE,800)
 rows=[('Python, SQL & Excel','Practiced',GREEN),('Analytics · ML · vision','Learning',GREEN),('Software · statistics · DSA','Learning',PURPLE),('Power BI · aptitude · interviews','Planned',BLUE),('AI/ML & Data Analytics · 2027','Target 2027',PURPLE)]
 for i,(label,status,color) in enumerate(rows):
  yy=y+58+i*(27 if not mobile else 66);b+=f'<circle cx="{x+24}" cy="{yy}" r="6" fill="{color if i<2 else PANEL}" stroke="{color}" stroke-width="2"/>'+txt(x+38,yy+5,label,12 if not mobile else 22,WHITE)
  bx=x+ww-(87 if not mobile else 155);b+=panel(bx,yy-10,75 if not mobile else 137,21 if not mobile else 31,color,10)+txt(bx+(37.5 if not mobile else 68),yy+5 if not mobile else yy+12,status,10 if not mobile else 19,WHITE,500,'text-anchor="middle"')
 save('milestones'+('-mobile' if mobile else '')+'.svg',w,h,b,'Reported internships, continuous learning and truthful career-learning roadmap')

def footer(mobile=False):
 w,h=(640,310) if mobile else (1024,215);b=''
 b+=panel(16,8,w-32,143 if not mobile else 210,GOLD,25)+txt(35,76,'“',61,GOLD,900)
 if mobile:
  b+=txt(75,61,'Build • Analyze •',34,WHITE,800,'font-style="italic"')+txt(75,104,'Automate • Solve',34,WHITE,800,'font-style="italic"')+txt(75,156,'Turning ideas into practical,',25,WHITE,500,'font-style="italic"')+txt(75,192,'data-driven solutions.',25,WHITE,500,'font-style="italic"')
 else:b+=txt(115,58,'Build • Analyze • Automate • Solve',35,WHITE,800,'font-style="italic"')+txt(222,106,'Turning ideas into practical, data-driven solutions.',26,WHITE,500,'font-style="italic"')
 for family,color in enumerate((GOLD,CYAN)):
  for i in range(24):
   pts=[]
   for k in range(41):
    x=w*k/40;y=h-44+26*math.sin(k/40*math.tau*2.0+family*1.35-i*.035)+i*.85
    pts.append((x,y))
   d='M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in pts)
   stroke=color if i else 'url(#waves)'
   b+=f'<path d="{d}" fill="none" stroke="{stroke}" stroke-width="{2 if i==0 else .7}" opacity="{.92 if i==0 else .46-i*.009}"'+(' filter="url(#glow)"' if i==0 else '')+'/>'
 save('footer'+('-mobile' if mobile else '')+'.svg',w,h,b,'Build • Analyze • Automate • Solve — Turning ideas into practical, data-driven solutions.')

def old_panels(name,groups,mobile=False):
 w,h=(640,640) if mobile else (1024,220);b=''
 for i,lines in enumerate(groups):
  x,y,cw,ch=(14,10+i*207,612,195) if mobile else (12+i*338,7,326,202)
  b+=panel(x,y,cw,ch,CYAN,15)+txt(x+18,y+39,lines[0],18,GOLD,800)
  for j,label in enumerate(lines[1:]):b+=txt(x+18,y+82+j*34,label,21 if mobile else 16,WHITE)
 save(name+('-mobile' if mobile else '')+'.svg',w,h,b,'Personally practiced, current learning or project technology; no proficiency score')

def activity(data,mobile=False):
 w,h=(640,535) if mobile else (1024,265);b=heading('GITHUB ACTIVITY',w,'github')
 # These are observations, never achievements inferred from decorative figures.
 total_contrib=sum(row['count'] for row in data['calendar']) if data.get('calendar') else 'Unavailable'
 rows=[('Public repositories',data.get('public_repositories','Unavailable')),('Observed contributions',total_contrib),('Public stars',data.get('public_stars') if data.get('public_stars') is not None else 'Not collected')]
 for i,(label,value) in enumerate(rows):
  x,y,cw=(20,66+i*82,600) if mobile else (20+i*331,66,320)
  b+=panel(x,y,cw,68,CYAN,12)+txt(x+15,y+25,label,19,WHITE,600)+txt(x+15,y+53,value,22,GOLD,800)
 dist=data.get('language_bytes') or data.get('primary_language_repositories',{});is_bytes=bool(data.get('language_bytes'));basis='LANGUAGE BYTES' if is_bytes else 'PRIMARY LANGUAGES / REPOSITORY COUNT';yy=337 if mobile else 168
 b+=txt(20,yy,basis,18,CYAN,700);s=sum(dist.values())
 for i,(label,count) in enumerate(dist.items()):
  if i>=6:break
  value=f'{label} {count/s:.1%}' if is_bytes and s else label+' '+str(count)+' '+('repo' if count==1 else 'repos')
  x,y=(20,yy+32+i*25) if mobile else (20+(i%3)*330,yy+31+(i//3)*27)
  b+=txt(x,y,value,17,WHITE)
 b+=txt(20,h-15,'Repository usage is not personal proficiency. Source: GitHub.',14,WHITE)
 return svg(w,h,b,'Verified public GitHub activity and source-labelled repository language distribution')

def calendar(data,mobile=False):
 rows=data.get('calendar');w,h=(640,350) if mobile else (1024,220);b=heading('GitHub Activity',w,'github')
 if not rows:return svg(w,h,b+txt(20,100,'CONTRIBUTION CALENDAR / UNAVAILABLE',20,WHITE)+txt(20,140,'No counts were invented.',18,WHITE),'Contribution calendar unavailable')
 from datetime import date,timedelta
 first=date.fromisoformat(rows[0]['date']);base=first-timedelta(days=(first.weekday()+1)%7);b+=txt(24,76,f'{sum(row["count"] for row in rows)} OBSERVED CONTRIBUTIONS',18,WHITE,700)
 colors=['#092613','#075c18','#088c25','#0fb733','#22e65c'];points=[]
 for row in rows:
  delta=(date.fromisoformat(row['date'])-base).days;xx=28+(delta//7)*(11 if mobile else 13.5);yy=(100 if mobile else 95)+(delta%7)*(18 if mobile else 13)
  b+=f'<rect x="{xx}" y="{yy}" width="{8 if mobile else 10}" height="{13 if mobile else 9}" rx="1" fill="{colors[row["level"]]}"><title>{row["date"]}: {row["count"]} contributions</title></rect>'
  if row['count']>0:points.append((xx+4,yy+4))
 if len(points)>1:
  path='M'+'L'.join(f'{x},{y}' for x,y in points);b+=f'<path d="{path}" fill="none" stroke="#c9ff98" stroke-width="1" opacity=".5"/>'
 if not mobile:
  b+=panel(754,64,246,126,CYAN,15)
  entries=[('code',str(data.get('public_repositories','Unavailable'))+' Public repositories'),('layers',str(sum(r['count'] for r in rows))+' Contributions'),('star',str(data['public_stars'])+' Public stars' if data.get('public_stars') is not None else 'Stars not collected')]
  for i,(symbol,label) in enumerate(entries):b+=glyph(symbol,768,79+i*33,22,GOLD if i!=1 else WHITE)+txt(802,96+i*33,label,17,WHITE,600)
 b+=txt(24,h-14,rows[0]['date']+' — '+rows[-1]['date']+' · observed GitHub calendar · static/reduced-motion safe',12 if not mobile else 14,WHITE)
 return svg(w,h,b,'Actual green contribution heatmap and observed statistics; no invented commits or branch count')

def build_all():
 data=json.loads((ROOT/'data/github-activity.json').read_text(encoding='utf-8'))
 for mobile in (False,True):
  hero(mobile);identity(mobile);tech_cards(mobile);milestones(mobile);footer(mobile)
  for project in PROJECTS:cover(project,mobile)
  old_panels('practiced-skills',[('PERSONALLY PRACTICED','Python fundamentals','SQL fundamentals · Excel'),('DATA FUNDAMENTALS','Basic analysis · Data cleaning','Visualization fundamentals'),('ML FUNDAMENTALS','Machine Learning basics','Academic learning in progress')],mobile)
  old_panels('project-technologies',[('DATA & MODELS','Pandas · NumPy · scikit-learn','Classification · Forecast evaluation'),('VISION & LOCAL AI','OpenCV · Haar/LBPH · HOG','Qwen · Kokoro · PocketSphinx'),('APPLICATION TOOLCHAIN','React · TypeScript · FastAPI','Streamlit · SQLite · Git/GitHub')],mobile)
  old_panels('current-learning',[('CURRENT LEARNING','Advanced Python · Advanced SQL','Data Structures & Algorithms'),('ANALYSIS','Statistical Analysis','Data Analytics tools'),('PLANNED','Power BI','Placement preparation')],mobile)
  # Compatibility assets retain the original names; all use the approved palette.
  for alias in ('experience','roadmap'):(A/(alias+('-mobile' if mobile else '')+'.svg')).write_text((A/('milestones'+('-mobile' if mobile else '')+'.svg')).read_text(encoding='utf-8'),encoding='utf-8')
  (A/('stats-strip'+('-mobile' if mobile else '')+'.svg')).write_text(stats_strip(data,mobile),encoding='utf-8')
  (A/('activity'+('-mobile' if mobile else '')+'.svg')).write_text(activity(data,mobile),encoding='utf-8')
  (A/('contributions'+('-mobile' if mobile else '')+'.svg')).write_text(calendar(data,mobile),encoding='utf-8')
 for name,label in [('nav-projects','Explore Projects'),('nav-github','GitHub Profile'),('nav-evidence','Evidence & Limits')]:
  save(name+'.svg',324,60,panel(4,4,316,52,GOLD if name=='nav-evidence' else CYAN,14)+txt(27,38,label,22,WHITE,700)+txt(285,38,'→',26,GOLD,700),label)
 save('section-projects.svg',1024,52,heading('PROJECTS',1024,'layers'),'PROJECTS')
 save('monogram.svg',160,100,mr(16,2,1),'MR metallic monogram with curved orbit')
 for project in PROJECTS:
  slug=project[0];names=['python','react','fastapi']
  if slug in ('churnguard','marketmind'):names=['python','pandas','numpy','scikitlearn','react','fastapi']
  if slug in ('presence','vector'):names=['python','opencv','react','fastapi']
  if slug=='recipe':names=['python','sql']
  b=''.join(icon(name,18+i*57,8,35,None,prefix=slug+'-tech-') for i,name in enumerate(names))
  save('projects/tech-'+slug+'.svg',400,53,b,'Verified project technologies — '+project[1])
 for name,label,color in [('button-repository','View Repository',CYAN),('button-details','View Details',GOLD)]:
  save(name+'.svg',260,58,panel(4,4,252,50,color,15)+txt(22,37,label,21,WHITE,700)+txt(224,37,'→',27,WHITE,700),label)
 print('Reference-matched blue, cyan and gold SVG components generated.')
