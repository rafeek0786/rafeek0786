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

# Presentation delegates to the approved reference style. Collection, validation,
# ownership/public-only scope and bounded refresh policy above are unchanged.
def _reference():
 import sys
 directory=str(ROOT/'scripts')
 if directory not in sys.path:sys.path.insert(0,directory)
 import reference_style
 return reference_style

def render_activity(data,mobile=False):return _reference().activity(data,mobile)
def render_calendar(data,mobile=False):return _reference().calendar(data,mobile)

def write(data):
 (ROOT/'data').mkdir(exist_ok=True);(ROOT/'assets').mkdir(exist_ok=True)
 # Validate before replacing any tracked output. No partial/network failure snapshot.
 outputs={ROOT/'data/github-activity.json':json.dumps(data,indent=2)+'\n',ROOT/'assets/activity.svg':render_activity(data),ROOT/'assets/activity-mobile.svg':render_activity(data,True),ROOT/'assets/contributions.svg':render_calendar(data),ROOT/'assets/contributions-mobile.svg':render_calendar(data,True),ROOT/'assets/stats-strip.svg':_reference().stats_strip(data),ROOT/'assets/stats-strip-mobile.svg':_reference().stats_strip(data,True)}
 for path,value in outputs.items():
  temporary=path.with_name(path.name+'.tmp');temporary.write_text(value,encoding='utf-8');temporary.replace(path)

def main():
 data=collect();write(data)
 print('Public GitHub snapshot updated. Calendar: '+data['calendar_status']+'. No private repository data or credentials logged.')
if __name__=='__main__':main()
