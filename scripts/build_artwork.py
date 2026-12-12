"""Reproducible original profile artwork. Standard library only; no external assets."""
from pathlib import Path
from html import escape
import math
ROOT=Path(__file__).resolve().parents[1]
A=ROOT/'assets'
CYAN='#53e9f4';VIOLET='#b4a0ff';SILVER='#edf3ff';MUTED='#b4c3db'
STYLE="""
text{font-family:'Segoe UI',Arial,sans-serif} .muted{fill:#b4c3db}.mono{font-family:Consolas,monospace;letter-spacing:2px}.orbit{transform-box:fill-box;transform-origin:center;animation:turn 28s linear infinite}.pulse{animation:pulse 6s ease-in-out infinite}.stream{animation:stream 8s ease-in-out infinite}@keyframes turn{to{transform:rotate(360deg)}}@keyframes pulse{50%{opacity:.45}}@keyframes stream{50%{transform:translateY(12px)}}@media(prefers-reduced-motion:reduce){.orbit,.pulse,.stream{animation:none!important}}
"""
def svg(name,w,h,body,title,desc='Original profile identity artwork; decorative geometry is not measured data.'):
 defs=f'<style>{STYLE}</style><defs><linearGradient id="edge"><stop stop-color="{CYAN}"/><stop offset="1" stop-color="#9b75ff"/></linearGradient><linearGradient id="metal" x2="1" y2="1"><stop stop-color="#ffffff"/><stop offset=".5" stop-color="#aab9d3"/><stop offset="1" stop-color="#eef7ff"/></linearGradient><radialGradient id="aura"><stop stop-color="#5d3fba" stop-opacity=".5"/><stop offset="1" stop-color="#070b16" stop-opacity="0"/></radialGradient><linearGradient id="panel" x2="1" y2="1"><stop stop-color="#111d32"/><stop offset="1" stop-color="#0a1020"/></linearGradient></defs>'
 content=f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="title desc"><title id="title">{escape(title)}</title><desc id="desc">{escape(desc)}</desc>{defs}<rect width="{w}" height="{h}" rx="22" fill="#070b16"/><rect x="1" y="1" width="{w-2}" height="{h-2}" rx="21" fill="none" stroke="#26334b"/>{body}</svg>'
 p=A/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(content,encoding='utf-8')
def text(x,y,value,size=24,color=SILVER,extra=''):
 return f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" {extra}>{escape(value)}</text>'
def monogram(x,y,scale=1):
 return f'<g transform="translate({x} {y}) scale({scale})"><path d="M0 52V0L24 31L48 0V52M63 52V0H87Q108 0 108 16Q108 33 87 33H63M84 33L111 52" fill="none" stroke="url(#metal)" stroke-width="7" stroke-linecap="square" stroke-linejoin="round"/><path d="M0 65H111" stroke="url(#edge)" stroke-width="3"/></g>'
def core(cx,cy,r):
 b=f'<circle cx="{cx}" cy="{cy}" r="{r*1.8}" fill="url(#aura)"/>'
 for k,rot in enumerate((-34,28,85)):
  b+=f'<ellipse cx="{cx}" cy="{cy}" rx="{r*1.43}" ry="{r*.52}" transform="rotate({rot} {cx} {cy})" fill="none" stroke="{CYAN if k==0 else VIOLET}" stroke-width="1.4" opacity=".65"/>'
 b+=f'<g class="orbit"><circle cx="{cx}" cy="{cy}" r="{r*1.16}" fill="none" stroke="{CYAN}" stroke-width="2" stroke-dasharray="4 19" opacity=".55"/></g><circle cx="{cx}" cy="{cy}" r="{r}" fill="#0c1428" stroke="url(#edge)" stroke-width="2"/>'
 for ratio in (.35,.65):
  b+=f'<ellipse cx="{cx}" cy="{cy}" rx="{r*ratio}" ry="{r}" fill="none" stroke="#698dc2" stroke-width=".8" opacity=".28"/><ellipse cx="{cx}" cy="{cy}" rx="{r}" ry="{r*ratio}" fill="none" stroke="#698dc2" stroke-width=".8" opacity=".28"/>'
 points=[]
 for i in range(16):
  a=i*math.tau/16;rr=r*(.62 if i%2 else .86);points.append((cx+math.cos(a)*rr,cy+math.sin(a)*rr))
 for i,(x,y) in enumerate(points):
  xx,yy=points[(i+5)%16];b+=f'<path d="M{x:.1f} {y:.1f}L{xx:.1f} {yy:.1f}" stroke="#506bb3" stroke-width="1" opacity=".5"/>'
 for x,y in points:b+=f'<circle class="pulse" cx="{x:.1f}" cy="{y:.1f}" r="3" fill="{CYAN}"/>'
 b+=f'<circle cx="{cx}" cy="{cy}" r="{r*.38}" fill="#111b37" stroke="url(#edge)" stroke-width="1.5"/>'+monogram(cx-r*.24,cy-r*.12,r*.0043)
 return b

def hero(mobile=False):
 w,h=(640,830) if mobile else (1120,470)
 b=f'<path d="M0 {h*.86}L{w} {h*.62}" stroke="#263251" fill="none"/>'
 # Sparse deterministic data paths: identity artwork, never measurements.
 for i in range(9):
  x=w*.56+i*w*.047;y=h*.11+(i%3)*h*.055
  b+=f'<path class="stream" d="M{x:.1f} {y:.1f}v{h*.23:.1f}" stroke="#5271ab" stroke-width="1" opacity=".18"/><circle class="pulse" cx="{x:.1f}" cy="{y:.1f}" r="2" fill="#53e9f4" opacity=".5"/>'
 if mobile:
  b+=monogram(42,42,.55)+text(42,158,'RA FEEK | INTELLIGENCE OS',20,CYAN, 'class="mono"')
  b+=text(40,235,'MOHAMMED',58)+text(40,303,'RAFEEK',70)
  b+=text(42,349,'Data Analytics · Artificial Intelligence',22,MUTED)+text(42,383,'Machine Learning · Practical Software',22,MUTED)
  b+=core(320,576,108)
  b+=text(42,772,'CURIOUS MIND. PRACTICAL WORK.',21,CYAN,'class="mono"')
 else:
  b+=monogram(42,35,.5)+text(127,62,'RA FEEK | INTELLIGENCE OS',18,CYAN,'class="mono"')
  b+=text(42,161,'MOHAMMED',59)+text(39,239,'RAFEEK',80)
  b+=text(44,292,'Data Analytics · Artificial Intelligence',23,MUTED)+text(44,327,'Machine Learning · Practical Software',23,MUTED)
  b+=text(44,420,'CURIOUS MIND. PRACTICAL WORK.',18,CYAN,'class="mono"')+core(864,240,108)
  b+=text(760,423,'OBSERVE / BUILD / EVALUATE',14,MUTED,'class="mono"')
 svg('hero-mobile.svg' if mobile else 'hero.svg',w,h,b,'Mohammed Rafeek — RA FEEK | INTELLIGENCE OS','Original MR monogram and animated orbital neural artwork. Data Analytics, Artificial Intelligence, Machine Learning. Motion respects reduced-motion settings.')

PRACTICED=[('01 / DATA','Python fundamentals','SQL fundamentals','Microsoft Excel'),('02 / ANALYSIS','Basic Data Analysis','Data Cleaning','Visualization fundamentals'),('03 / FOUNDATION','Machine Learning fundamentals','Academic AI & ML foundation','Learning through practical work')]
LEARNING=[('DEVELOPING DEPTH','Advanced Python','Advanced SQL'),('BUILDING REASONING','Data Structures & Algorithms','Statistical Analysis'),('CAREER DIRECTION','Data Analytics tools','Technical communication')]
STACK=[('DATA & MODELS','Pandas · NumPy · scikit-learn','Classification · time-series evaluation'),('VISION & LOCAL AI','OpenCV · Haar / LBPH · HOG','Qwen / llama.cpp · Kokoro'),('APPLICATION TOOLCHAIN','React · TypeScript · FastAPI','Streamlit · SQLite · Git / GitHub')]
def panels(name,groups,mobile=False):
 w,h=(640,720) if mobile else (1120,310);b=''
 for i,lines in enumerate(groups):
  x,y,ww,hh=(22,20+i*230,596,215) if mobile else (20+i*366,20,348,270)
  b+=f'<rect x="{x}" y="{y}" width="{ww}" height="{hh}" rx="16" fill="url(#panel)" stroke="#303e5c"/><path d="M{x+22} {y+26}h30" stroke="url(#edge)" stroke-width="3"/>'
  b+=text(x+22,y+64,lines[0],17,CYAN,'class="mono"')
  for j,label in enumerate(lines[1:]):b+=text(x+22,y+106+j*40,label,23 if mobile else 18,MUTED)
 svg(name+('-mobile' if mobile else '')+'.svg',w,h,b,name.replace('-',' ').title(),'User-confirmed learning categories; project technologies are not proficiency ratings.')
PROJECTS=[('churnguard','01','CHURNGUARD AI','Customer intelligence','#59e0ae','FLOW / CLASSIFY / EVALUATE'),('marketmind','02','MARKETMIND AI','Small Business Sales Intelligence Platform','#ffc371','EXPLORE / FORECAST / EVALUATE'),('presence','03','PRESENCE','AI Face Recognition Attendance System','#c7adff','CONSENT / MATCH / RECORD'),('vector','04','VECTOR VISION','Human Detection System','#ffae74','FRAMES / DETECT / REVIEW'),('jarvis','05','JARVIS','Local conversation & British speech','#ee9dde','ASK / ANSWER / VERIFY'),('recipe','06','RECIPE CARD FINDER','Practical recipe organization','#f4ca91','INGREDIENTS / SEARCH / DISCOVER')]
def cover(item,mobile=False):
 slug,num,title,subtitle,color,verb=item;w,h=(640,300) if mobile else (1120,240)
 b=f'<rect x="0" width="8" height="{h}" rx="4" fill="{color}"/><circle cx="{w-85}" cy="100" r="160" fill="url(#aura)"/>'
 b+=text(34,46,num+' / PROJECT STUDY',16,color,'class="mono"')+text(33,111,title,32 if mobile else 40)
 if mobile and slug=='marketmind':b+=text(34,151,'Small Business Sales',24,MUTED)+text(34,184,'Intelligence Platform',24,MUTED)
 else:b+=text(34,151,subtitle,22 if mobile else 23,MUTED)
 b+=text(34,h-34,verb,14 if mobile else 16,color,'class="mono"')
 icon_start=len(b)
 cx,cy=940,117
 if slug=='jarvis':b+=core(cx,cy,57)
 elif slug=='marketmind':
  b+='<g stroke="#39435b" stroke-width="1"><path d="M820 60V180H1050M820 140H1050M820 100H1050"/></g><path d="M830 164L870 132L910 145L950 97L995 109L1040 65" fill="none" stroke="'+color+'" stroke-width="3"/>'
 elif slug=='presence':
  b+=f'<rect x="884" y="56" width="112" height="122" rx="24" fill="#17162b" stroke="{color}"/><circle cx="940" cy="105" r="22" fill="none" stroke="{color}" stroke-width="2"/><path d="M904 155Q940 117 976 155" fill="none" stroke="{color}" stroke-width="2"/>'
 elif slug=='vector':
  b+=f'<path d="M866 80V55H895M985 55H1014V80M866 152V180H895M985 180H1014V152" fill="none" stroke="{color}" stroke-width="3"/><circle cx="940" cy="91" r="14" fill="none" stroke="{color}"/><path d="M940 105V144M940 117L918 131M940 117L962 131M940 144L924 166M940 144L956 166" fill="none" stroke="{color}" stroke-width="3"/>'
 elif slug=='recipe':
  b+=f'<path d="M870 60Q905 52 940 73Q975 52 1010 60V174Q975 166 940 188Q905 166 870 174Z" fill="#24211e" stroke="{color}" stroke-width="2"/><path d="M940 73V188M886 92h34M886 110h34M960 92h34M960 110h34M886 131h34" stroke="{color}" stroke-width="2"/>'
 else:
  for i,(x,y) in enumerate([(845,110),(925,63),(925,155),(1020,110)]):
   if i:b+=f'<path d="M845 110L{x} {y}" stroke="{color}" opacity=".5"/>'
   b+=f'<circle cx="{x}" cy="{y}" r="16" fill="#10231f" stroke="{color}" stroke-width="2"/>'
 if not mobile:b+=text(854,220,'IDENTITY ARTWORK',11,MUTED,'class="mono"')
 if mobile:b=b[:icon_start]+'<g transform="translate(-40 25) scale(.6)">'+b[icon_start:]+'</g>'
 svg('projects/'+slug+('-mobile' if mobile else '')+'.svg',w,h,b,title+' — project identity cover')

def experience(mobile=False):
 w,h=(640,450) if mobile else (1120,230);b=''
 for i,(name,detail) in enumerate([('NoviTech R&D','One-month internship · Coimbatore'),('Infosys Springboard','Two-month virtual internship')]):
  x,y=(28,30+i*202) if mobile else (28+i*548,30)
  ww=584 if mobile else 520
  b+=f'<rect x="{x}" y="{y}" width="{ww}" height="175" rx="16" fill="url(#panel)" stroke="#33415e"/><circle cx="{x+30}" cy="{y+36}" r="5" fill="{CYAN}"/>'
  b+=text(x+48,y+43,'EXPERIENCE / 0'+str(i+1),16,CYAN,'class="mono"')+text(x+24,y+92,name,31)+text(x+24,y+135,detail,22,MUTED)
 svg('experience'+('-mobile' if mobile else '')+'.svg',w,h,b,'Internship experience supplied by Mohammed Rafeek','NoviTech R&D: one-month internship, Coimbatore. Infosys Springboard: two-month virtual internship. No unverified dates or duties.')
def roadmap(mobile=False):
 entries=[('FOUNDATION · IN PROGRESS','Final-year B.Sc. AI & ML'),('PRACTICE · ONGOING','Data analysis & practical projects'),('DEPTH · CURRENT LEARNING','Python, SQL, statistics & DSA'),('DIRECTION · 2027 GOAL','Begin a professional IT career')]
 w,h=(640,620) if mobile else (1120,280);b=''
 for i,(label,detail) in enumerate(entries):
  x,y=(32,32+i*145) if mobile else (24+i*274,30)
  b+=f'<path d="M{x+10} {y+18}'+('v125' if mobile else 'h260')+f'" stroke="#384361" stroke-width="2"/><circle cx="{x+10}" cy="{y+18}" r="7" fill="{CYAN if i<2 else VIOLET}"/>'
  if mobile:b+=text(x+32,y+25,label,19,CYAN)+text(x+32,y+73,detail,25,MUTED)
  else:
   parts=label.split(' · ');b+=text(x,y+70,parts[0],17,CYAN)+text(x,y+103,parts[1],15,VIOLET)
   # Use controlled wraps in identity artwork; full text is repeated accessibly in README.
   words=detail.split();line='';lines=[]
   for word in words:
    if len(line+' '+word)>23:lines.append(line);line=word
    else:line=(line+' '+word).strip()
   lines.append(line)
   for j,line in enumerate(lines):b+=text(x,y+151+j*28,line,19,MUTED)
 svg('roadmap'+('-mobile' if mobile else '')+'.svg',w,h,b,'Career mission: ongoing foundations, current learning and a 2027 goal')
def footer(mobile=False):
 w,h=(640,240) if mobile else (1120,175);b=monogram(32,38,.6)+text(132,65,'MOHAMMED RAFEEK',26)+text(132,103,'Data · Intelligence · Innovation',20,MUTED)
 b+=f'<path class="pulse" d="M32 {h-26}H{w-32}" stroke="url(#edge)" stroke-width="2"/>'
 if mobile:b+=text(32,173,'Keep learning. Build with purpose.',25,CYAN)
 else:b+=text(680,83,'Keep learning. Build with purpose.',21,CYAN)
 svg('footer'+('-mobile' if mobile else '')+'.svg',w,h,b,'Mohammed Rafeek — Data, Intelligence, Innovation')
def button(name,label):
 svg(name+'.svg',380,68,f'<rect x="1" y="1" width="378" height="66" rx="15" fill="url(#panel)" stroke="#4a6988"/>'+text(26,43,label,23,CYAN)+f'<path d="M334 26L345 34L334 42M322 34H345" fill="none" stroke="{CYAN}" stroke-width="2"/>',label)
def main():
 for mobile in (False,True):
  hero(mobile)
  panels('practiced-skills',PRACTICED,mobile);panels('current-learning',LEARNING,mobile);panels('project-technologies',STACK,mobile)
  experience(mobile);roadmap(mobile);footer(mobile)
  for item in PROJECTS:cover(item,mobile)
 button('nav-projects','Explore the projects');button('nav-github','Connect on GitHub');button('nav-evidence','Read the evidence')
 # Original compact mark, usable independently from the hero.
 svg('monogram.svg',160,120,monogram(25,23,.95),'MR — Mohammed Rafeek monogram')
 print('Original responsive SVG identity artwork generated.')
if __name__=='__main__':main()
