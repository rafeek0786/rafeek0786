from pathlib import Path
import re,xml.etree.ElementTree as ET
ROOT=Path(__file__).resolve().parents[1]
readme=(ROOT/'README.md').read_text(encoding='utf-8',errors='strict')
projects=('ChurnGuard-AI','AI-Sales-Forecasting','AI-Face-Recognition-Attendance','Human-Detection-System','AI-Voice-Assistant','recipe-card-finder')
for name in projects:assert 'https://github.com/rafeek0786/'+name in readme,name
for file in ROOT.rglob('*.md'):
 if '.git' in file.parts:continue
 text=file.read_text(encoding='utf-8',errors='strict')
 for link in re.findall(r'!?\[[^\]]*\]\(([^)]+)\)',text):
  if '://' in link or link.startswith('#'):continue
  assert (file.parent/link.split('#')[0]).is_file(),(file,link)
for file in (ROOT/'assets').glob('*.svg'):
 tree=ET.fromstring(file.read_text(encoding='utf-8'));assert tree.get('viewBox')
 for node in tree.iter():
  assert node.tag.split('}')[-1] not in ('script','foreignObject')
  assert not any(k.lower().startswith('on') for k in node.attrib)
  assert not any(k.split('}')[-1] in ('href','src') and not v.startswith('#') for k,v in node.attrib.items())
assert len(list((ROOT/'assets').glob('*.svg')))==1
print('Profile UTF-8, six repository links, local links and original SVG checks passed.')
