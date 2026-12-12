"""Bounded, public GitHub evidence. No invented zeros on unavailable observations."""
from pathlib import Path
from html import escape
from html.parser import HTMLParser
from datetime import datetime,date,timedelta,timezone
import json,os,re,urllib.request
ROOT=Path(__file__).resolve().parents[1]
USER='rafeek0786'
PROJECTS=('ChurnGuard-AI','AI-Sales-Forecasting','AI-Face-Recognition-Attendance','Human-Detection-System','AI-Voice-Assistant')
class Calendar(HTMLParser):
 def __init__(self):super().__init__();self.cells={};self.tooltips={};self.active=None;self.parts=[]
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if tag=='td' and 'data-date' in a:
   day=date.fromisoformat(a['data-date']);level=int(a['data-level']);assert 0<=level<=4
   self.cells[a['id']]={'date':day.isoformat(),'level':level}
  if tag=='tool-tip' and a.get('for') in self.cells:self.active=a['for'];self.parts=[]
 def handle_data(self,data):
  if self.active:self.parts.append(data)
 def handle_endtag(self,tag):
  if tag=='tool-tip' and self.active:
   text=' '.join(self.parts);match=re.search(r'([\d,]+) contributions?',text)
   if match:count=int(match.group(1).replace(',',''))
   elif 'No contributions' in text:count=0
   else:raise ValueError('Unrecognized public calendar tooltip; no counts inferred')
   if count<0 or count>100000:raise ValueError('Calendar count outside bounds')
   self.tooltips[self.active]=count;self.active=None
 def observations(self,today):
  rows=[]
  for key,cell in self.cells.items():
   if date.fromisoformat(cell['date'])>today:continue
   if key not in self.tooltips:raise ValueError('Missing calendar count; no data fabricated')
   rows.append({**cell,'count':self.tooltips[key]})
  rows.sort(key=lambda row:row['date'])
  if not 300<=len(rows)<=371:raise ValueError('Incomplete public calendar')
  if len({row['date'] for row in rows})!=len(rows):raise ValueError('Duplicate calendar dates')
  return rows

def request(url,*,api=False):
 headers={'User-Agent':'rafeek0786-public-profile-evidence','Accept':'application/vnd.github+json' if api else 'text/html'}
 # Only the workflow-provided scoped token, never a stored personal credential.
 token=os.environ.get('GITHUB_TOKEN') if os.environ.get('GITHUB_ACTIONS')=='true' else None
 if api and token:headers['Authorization']='Bearer '+token
 with urllib.request.urlopen(urllib.request.Request(url,headers=headers),timeout=25) as response:
  raw=response.read(3*1024*1024+1)
  if len(raw)>3*1024*1024:raise ValueError('Public response exceeded bound')
 return json.loads(raw) if api else raw.decode('utf-8')
def api(path):return request('https://api.github.com/'+path,api=True)

def collect():
 now=datetime.now(timezone.utc);repos=[]
 for page in range(1,4):
  batch=api(f'users/{USER}/repos?type=owner&per_page=100&page={page}')
  for repo in batch:
   if repo.get('private') is not False or repo.get('owner',{}).get('login','').lower()!=USER:
    raise ValueError('Only owned public repository metadata is permitted')
   if not re.fullmatch(r'[A-Za-z0-9_.-]{1,100}',repo.get('name','')):
    raise ValueError('Invalid public repository identifier')
  repos+=batch
  if len(batch)<100:break
 else:raise ValueError('Repository pagination exceeded bound; snapshot retained')
 languages={};original=[r for r in repos if not r['fork']]
 # Every original public repository must fit the language-query budget; never
 # show a partial selection as a complete language distribution.
 if len(original)>30:raise ValueError('Language query budget exceeded; previous snapshot retained')
 for repo in original:
  for language,count in api(f"repos/{USER}/{repo['name']}/languages").items():
   if isinstance(count,bool) or not isinstance(count,int) or count<0:raise ValueError('Invalid language bytes')
   languages[language]=languages.get(language,0)+count
 workflows=[]
 for project in PROJECTS:
  result=api(f'repos/{USER}/{project}/actions/runs?branch=main&per_page=1')['workflow_runs']
  if result:
   row=result[0];workflows.append({k:row[k] for k in ('name','status','conclusion','head_sha','html_url')}|{'repository':project})
  else:workflows.append({'repository':project,'status':'unavailable','conclusion':None})
 events=api(f'users/{USER}/events/public?per_page=100');types={}
 for event in events:types[event['type']]=types.get(event['type'],0)+1
 calendar=None;calendar_status='unavailable'
 try:
  start=now.date()-timedelta(days=365)
  parser=Calendar();parser.feed(request(f'https://github.com/users/{USER}/contributions?from={start.isoformat()}&to={now.date().isoformat()}'))
  calendar=parser.observations(now.date());calendar_status='verified public calendar'
 except (OSError,ValueError,KeyError,AssertionError):pass
 return {'schema':1,'generated_at':now.isoformat(),'source':'GitHub public REST API and public contribution calendar','owner':USER,'public_repositories':len(repos),'original_public_repositories':len(original),'public_stars':sum(r['stargazers_count'] for r in repos),'public_forks':sum(r['forks_count'] for r in repos),'language_bytes':dict(sorted(languages.items(),key=lambda item:-item[1])),'recent_public_events':{'returned':len(events),'limit':100,'earliest_returned':min((e['created_at'] for e in events),default=None),'latest_returned':max((e['created_at'] for e in events),default=None),'types':types},'workflows':workflows,'calendar_status':calendar_status,'calendar':calendar,'limitations':['Language bytes describe repository contents, not personal proficiency.','Recent public events are a bounded API sample, not lifetime activity.','Calendar counts are what GitHub exposes publicly; no private repository details are collected.','Public snapshot is timestamped and may lag current activity.']}

def shell(w,h,body,title):
 return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="title"><title id="title">{escape(title)}</title><style>text{{font-family:Segoe UI,Arial,sans-serif;fill:#edf3ff}}.sub{{fill:#b4c3db}}.trail{{stroke-dasharray:22 1000;animation:travel 20s linear infinite}}@keyframes travel{{to{{stroke-dashoffset:-1022}}}}@media(prefers-reduced-motion:reduce){{.trail{{animation:none}}}}</style><rect x="1" y="1" width="{w-2}" height="{h-2}" rx="20" fill="#090f1d" stroke="#34405b"/>{body}</svg>'
def txt(x,y,value,size=22,sub=False):return f'<text x="{x}" y="{y}" font-size="{size}"'+(' class="sub"' if sub else '')+'>'+escape(str(value))+'</text>'
def render_activity(data,mobile=False):
 w,h=(640,640+max(0,len(data['language_bytes'] or data.get('primary_language_repositories',{}))-2)*38) if mobile else (1120,430);stamp=data['generated_at'][:16].replace('T',' ')+' UTC';b=txt(26,42,'PUBLIC GITHUB / OBSERVED SNAPSHOT',18)+txt(26,76,stamp,17,True)
 metrics=[('PUBLIC REPOSITORIES',data['public_repositories']),('ORIGINAL PUBLIC REPOS',data['original_public_repositories']),('OBSERVED CONTRIBUTIONS',sum(row['count'] for row in data['calendar']) if data['calendar'] else 'Unavailable')]
 for i,(label,value) in enumerate(metrics):
  x,y=(26,113+i*105) if mobile else (26+i*360,112)
  b+=f'<rect x="{x}" y="{y}" width="{588 if mobile else 342}" height="90" rx="12" fill="#111c30" stroke="#303e59"/>'+txt(x+18,y+28,label,15,True)+txt(x+18,y+69,value,34)
 y=463 if mobile else 251
 distribution=data['language_bytes'] or data.get('primary_language_repositories',{})
 b+=txt(26,y,'LANGUAGE BYTES' if data['language_bytes'] else 'PRIMARY LANGUAGES / REPOSITORY COUNT',18)
 total=sum(distribution.values());palette=['#53e9f4','#b4a0ff','#f4ca91','#9be8b6','#e6a4d8','#a8bee9'];x=26;barw=w-52
 for i,(language,count) in enumerate(distribution.items()):
  length=barw*count/total if total else 0
  b+=f'<rect x="{x:.2f}" y="{y+18}" width="{length:.2f}" height="12" fill="{palette[i%len(palette)]}"/>';x+=length
 for i,(language,count) in enumerate(list(distribution.items())[:6]):
  xx,yy=(26,y+67+i*38) if mobile else (26+(i%3)*360,y+65+(i//3)*34)
  b+=f'<circle cx="{xx+5}" cy="{yy-6}" r="5" fill="{palette[i%len(palette)]}"/>'+txt(xx+18,yy,(f'{language} {count/total:.1%}' if data['language_bytes'] else f'{language} {count} '+('repo' if count==1 else 'repos')) if total else language,19,True)
 b+=txt(26,h-48,'Code composition is not personal proficiency.',18,True)+txt(26,h-20,'Source: GitHub REST API · full values in data/github-activity.json',13,True)
 return shell(w,h,b,'Actual public GitHub repository snapshot; '+('language-byte distribution' if data['language_bytes'] else 'primary-language repository counts'))
def render_calendar(data,mobile=False):
 rows=data['calendar'];w,h=(640,330) if mobile else (1120,265)
 if not rows:return shell(w,h,txt(26,55,'CONTRIBUTION CALENDAR / UNAVAILABLE',23)+txt(26,105,'GitHub calendar could not be verified. No counts were invented.',21,True),'Contribution calendar unavailable')
 first=date.fromisoformat(rows[0]['date']);base=first-timedelta(days=(first.weekday()+1)%7)
 b=txt(26,38,'CONTRIBUTION TRAIL' if mobile else 'CONTRIBUTION TRAIL / '+str(sum(r['count'] for r in rows))+' OBSERVED CONTRIBUTIONS',22 if mobile else 18)+txt(26,76 if mobile else 68,rows[0]['date']+' — '+rows[-1]['date'],18 if mobile else 16,True)
 if mobile:b+=txt(26,120,str(sum(r['count'] for r in rows))+' observed contributions',26)
 palette=['#16223a','#244f65','#267e8d','#3eafb9','#64e8ee'];points=[]
 for row in rows:
  day=date.fromisoformat(row['date']);delta=(day-base).days;x=28+(delta//7)*(11 if mobile else 19);y=(150 if mobile else 89)+(delta%7)*(14 if mobile else 18)
  b+=f'<rect x="{x}" y="{y}" width="{8 if mobile else 13}" height="{10 if mobile else 13}" rx="3" fill="{palette[row["level"]]}"><title>{row["date"]}: {row["count"]} contributions</title></rect>'
  if row['count']>0:points.append((x+(4 if mobile else 6.5),y+(5 if mobile else 6.5)))
 if len(points)>1:
  path='M'+'L'.join(f'{x},{y}' for x,y in points)
  b+=f'<path class="trail" d="{path}" fill="none" stroke="#d7c2ff" stroke-width="3" stroke-linecap="round" opacity=".85"/>'
 b+=txt(26,281 if mobile else 244,'Actual active dates · decorative motion' if mobile else 'Snake follows actual active dates; motion is decorative. Reduced-motion fallback included.',18 if mobile else 15,True)
 return shell(w,h,b,'Contribution snake over actual GitHub-visible dates; no invented contributions')
def write(data):
 (ROOT/'data').mkdir(exist_ok=True);(ROOT/'assets').mkdir(exist_ok=True)
 # Validate before replacing any tracked output. No partial/network failure snapshot.
 outputs={ROOT/'data/github-activity.json':json.dumps(data,indent=2)+'\n',ROOT/'assets/activity.svg':render_activity(data),ROOT/'assets/activity-mobile.svg':render_activity(data,True),ROOT/'assets/contributions.svg':render_calendar(data),ROOT/'assets/contributions-mobile.svg':render_calendar(data,True)}
 for path,value in outputs.items():
  temporary=path.with_name(path.name+'.tmp');temporary.write_text(value,encoding='utf-8');temporary.replace(path)

def main():
 data=collect();write(data)
 print('Public GitHub snapshot updated. Calendar: '+data['calendar_status']+'. No private repository data or credentials logged.')
if __name__=='__main__':main()
