"""Offline, dependency-free validation for the profile repository."""
from pathlib import Path
from html.parser import HTMLParser
import ast,hashlib,json,re,xml.etree.ElementTree as ET
ROOT=Path(__file__).resolve().parents[1]
PROJECTS=('ChurnGuard-AI','AI-Sales-Forecasting','AI-Face-Recognition-Attendance','Human-Detection-System','AI-Voice-Assistant','recipe-card-finder')
class Links(HTMLParser):
 def __init__(self):super().__init__();self.links=[];self.images=[]
 def handle_starttag(self,tag,attrs):
  attrs=dict(attrs)
  if tag in ('a','img','source'):
   for key in ('href','src','srcset'):
    if key in attrs:self.links.append(attrs[key])
  if tag=='img':
   assert attrs.get('alt','').strip(),'Meaningful image alt text required'
   self.images.append(attrs)
  assert tag not in ('script','iframe','canvas','object','embed'),'Unsupported README element'
  assert not any(key.lower().startswith('on') for key in attrs),'Inline script handler'

def main():
 readme=(ROOT/'README.md').read_text(encoding='utf-8',errors='strict')
 for name in PROJECTS:assert 'https://github.com/rafeek0786/'+name in readme,name
 assert 'MarketMind AI — Small Business Sales Intelligence Platform' in readme
 assert 'unresolved' in readme.lower() and 'wake-word' in readme.lower()
 assert 'Nehru Arts and Science College, Coimbatore' in readme
 for file in ROOT.rglob('*.md'):
  if '.git' in file.parts:continue
  text=file.read_text(encoding='utf-8',errors='strict');parser=Links();parser.feed(text)
  assert not re.search(r'[A-Za-z]:[\\/]Users[\\/][A-Za-z0-9_-]+',text),'Personal absolute path'
  links=parser.links+re.findall(r'!?\[[^\]]*\]\(([^)]+)\)',text)
  for link in links:
   if '://' in link:
    assert link.startswith('https://'),'Only public HTTPS external links'
    continue
   if link.startswith('#'):continue
   target=(file.parent/link.split('#')[0]).resolve()
   assert target.is_relative_to(ROOT.resolve()) and target.is_file(),(file.name,link)
 first=readme.index('<details>\n<summary>My Local Startup Commands</summary>');last=readme.index('</details>',first)+len('</details>')
 startup=readme[first:last]
 assert hashlib.sha256(startup.encode()).hexdigest()==(ROOT/'data/startup-section.sha256').read_text().strip(),'Startup instructions changed'
 assert startup.count('scripts/start.py')==5 and startup.count('Set-Location')==1 and '--server.port 8606' in startup
 svgs=list((ROOT/'assets').rglob('*.svg'));assert len(svgs)>=30
 for file in svgs:
  text=file.read_text(encoding='utf-8');tree=ET.fromstring(text)
  assert tree.get('viewBox') and tree.find('{http://www.w3.org/2000/svg}title') is not None
  assert '@import' not in text and 'javascript:' not in text.lower()
  for node in tree.iter():
   assert node.tag.split('}')[-1] not in ('script','foreignObject','image','a','iframe')
   assert not any(k.lower().startswith('on') for k in node.attrib)
   assert not any(k.split('}')[-1] in ('href','src') and not value.startswith('#') for k,value in node.attrib.items())
  if '@keyframes' in text:assert 'prefers-reduced-motion' in text
 for record in json.loads((ROOT/'data/screenshot-provenance.json').read_text(encoding='utf-8')):
  assert hashlib.sha256((ROOT/record['file']).read_bytes()).hexdigest()==record['sha256']
  assert record['source_repository'].startswith('https://github.com/rafeek0786/')
 # Imported brand geometry remains pinned and contains only local SVG primitives.
 collector=(ROOT/'scripts/update_activity.py').read_text(encoding='utf-8');lines=collector.splitlines(keepends=True)
 expected=json.loads((ROOT/'data/collector-logic.sha256.json').read_text(encoding='utf-8'))
 actual={node.name:hashlib.sha256(''.join(lines[node.lineno-1:node.end_lineno]).encode()).hexdigest() for node in ast.parse(collector).body if isinstance(node,ast.FunctionDef) and node.name in expected}
 assert actual==expected,'Existing bounded public-data collection logic changed'
 for entry in json.loads((ROOT/'data/brand-sources.json').read_text(encoding='utf-8')):
  assert hashlib.sha256((ROOT/'assets/vendor'/(entry['name']+'.svg')).read_bytes()).hexdigest()==entry['sha256']
 paragraphs=set(hashlib.sha256(part.encode()).hexdigest() for part in re.findall(r'<p>.*?</p>',readme,re.S))
 assert set(json.loads((ROOT/'data/project-prose.sha256.json').read_text(encoding='utf-8'))).issubset(paragraphs),'Protected project descriptions or limitations changed'
 for slug in ('churnguard','marketmind','presence','vector','jarvis','recipe'):
  assert f'id="project-{slug}"' in readme and f'href="#project-{slug}"' in readme
 assert 'Power BI is planned learning' in readme
 data=json.loads((ROOT/'data/github-activity.json').read_text(encoding='utf-8'))
 assert data['owner']=='rafeek0786' and data['schema']==1 and data['generated_at']
 assert data['public_repositories']>=data['original_public_repositories']>=0
 if data['calendar']:
  assert len({row['date'] for row in data['calendar']})==len(data['calendar'])
  assert all(isinstance(row['count'],int) and row['count']>=0 and 0<=row['level']<=4 for row in data['calendar'])
 total=sum(file.stat().st_size for folder in (ROOT/'assets',ROOT/'docs/screenshots') for file in folder.rglob('*') if file.is_file())
 assert total<3*1024*1024,'Profile artwork/image budget exceeded'
 print(f'PASS: six projects, preserved startup commands, UTF-8/local/HTML links, {len(svgs)} safe responsive SVGs, six genuine screenshot hashes, public-data schema; assets {total/1024:.0f} KiB.')
if __name__=='__main__':main()
