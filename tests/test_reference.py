"""Reference-style regression checks: presentation, truthfulness and preservation."""
from pathlib import Path
import sys,unittest,xml.etree.ElementTree as ET,re,json,hashlib
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'scripts'))
import reference_style as art
NS={'s':'http://www.w3.org/2000/svg'}
class ReferenceTests(unittest.TestCase):
 def test_thirteen_equal_technology_cards_both_layouts(self):
  for name in ('technical-skills.svg','technical-skills-mobile.svg'):
   tree=ET.parse(ROOT/'assets'/name);cards=tree.findall('.//s:rect[@data-technology]',NS)
   self.assertEqual(len(cards),13)
   self.assertEqual(len({(card.get('width'),card.get('height')) for card in cards}),1)
   power=next(card for card in cards if card.get('data-technology')=='powerbi');self.assertEqual(power.get('stroke'),'#FFC928')
 def test_power_bi_is_planned_not_personally_practiced(self):
  row=next(row for row in art.TECH if row[0]=='powerbi');self.assertEqual(row[3],'L')
  self.assertIn('Power BI is planned learning',(ROOT/'README.md').read_text(encoding='utf-8'))
 def test_capability_bars_never_publish_proficiency_percentages(self):
  svg=(ROOT/'assets/technical-skills.svg').read_text(encoding='utf-8')
  displayed=' '.join(''.join(node.itertext()) for node in ET.fromstring(svg).findall('.//s:text',NS))
  self.assertIsNone(re.search(r'\d+(?:\.\d+)?%',displayed))
  for status in ('Practicing','Fundamentals','Project tech'):self.assertIn(status,svg)
 def test_learning_never_claims_unverified_credentials(self):
  tree=ET.parse(ROOT/'assets/milestones.svg');text=' '.join(tree.getroot().itertext())
  self.assertNotIn('Record pending',text);self.assertIn('Python practice',text);self.assertIn('Continuous Learning',text)
  summary=art.stats_strip({'public_repositories':7});self.assertIn('Learning',summary);self.assertNotIn('Pending',summary);self.assertNotIn('2 Certifications',summary)
 def test_reference_palette_is_preserved(self):
  self.assertEqual((art.BG,art.PANEL,art.CYAN,art.BLUE,art.GOLD),('#030B16','#07192B','#00D9FF','#008CFF','#FFC928'))
 def test_project_prose_preserved_and_navigation_is_real(self):
  source=(ROOT/'README.md').read_text(encoding='utf-8');paragraphs={hashlib.sha256(p.encode()).hexdigest() for p in re.findall(r'<p>.*?</p>',source,re.S)}
  expected=set(json.loads((ROOT/'data/project-prose.sha256.json').read_text(encoding='utf-8')));self.assertTrue(expected.issubset(paragraphs))
  for row in art.PROJECTS:self.assertIn(f'id="project-{row[0]}"',source);self.assertIn(f'href="#project-{row[0]}"',source)
 def test_six_genuine_screenshots_remain_expandable(self):
  source=(ROOT/'README.md').read_text(encoding='utf-8');self.assertEqual(source.count('View the genuine application screenshot'),6)
  records=json.loads((ROOT/'data/screenshot-provenance.json').read_text(encoding='utf-8'));self.assertEqual(len(records),6)
  for record in records:self.assertEqual(hashlib.sha256((ROOT/record['file']).read_bytes()).hexdigest(),record['sha256'])
 def test_footer_exact_words_and_wave_artwork(self):
  source=(ROOT/'README.md').read_text(encoding='utf-8');self.assertIn('Build • Analyze • Automate • Solve',source);self.assertIn('Turning ideas into practical, data-driven solutions.',source)
  for name in ('footer.svg','footer-mobile.svg'):
   svg=(ROOT/'assets'/name).read_text(encoding='utf-8');self.assertIn('url(#waves)',svg)
 def test_unavailable_metrics_do_not_become_fabricated_branches(self):
  data={'calendar':None,'public_repositories':7,'language_bytes':{},'primary_language_repositories':{}}
  self.assertIn('Unavailable',art.activity(data));self.assertIn('UNAVAILABLE',art.calendar(data));self.assertNotIn('2 Branches',art.calendar(data))
 def test_professional_headline_and_honest_learning(self):
  headline='Aspiring AI/ML Engineer | Data Analyst | B.Sc. AIML Student'
  self.assertIn(headline,(ROOT/'README.md').read_text(encoding='utf-8'))
  for name in ('hero.svg','hero-mobile.svg'):
   self.assertIn(headline,' '.join(ET.parse(ROOT/'assets'/name).getroot().itertext()))
  for name in ('milestones.svg','milestones-mobile.svg'):
   text=' '.join(ET.parse(ROOT/'assets'/name).getroot().itertext())
   self.assertNotIn('Python Basic',text);self.assertNotIn('SQL Basic',text)
   self.assertIn('Power BI',text);self.assertIn('2027',text)
 def test_approved_primitive_artwork_remains_locked(self):
  def node(e):
   return [e.tag,sorted(e.attrib.items()),e.text if e.tag.endswith('}style') else None,[node(c) for c in e if c.tag.rsplit('}',1)[-1] not in {'text','tspan','title','desc'}]]
  for name,digest in json.loads((ROOT/'data/visual-lock.sha256.json').read_text()).items():
   self.assertEqual(hashlib.sha256(json.dumps(node(ET.parse(ROOT/name).getroot()),sort_keys=True).encode()).hexdigest(),digest,name)
if __name__=='__main__':unittest.main()
