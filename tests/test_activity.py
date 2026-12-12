"""Isolated parser/render/security tests. No network, credentials or applications."""
from pathlib import Path
from datetime import date,timedelta
import importlib.util,json,tempfile,unittest
from unittest.mock import patch
P=Path(__file__).resolve().parents[1]/'scripts/update_activity.py'
spec=importlib.util.spec_from_file_location('activity',P);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)

def fixture(count=300):
 html=[]
 for i in range(count):
  day=(date(2026,1,1)+timedelta(days=i)).isoformat();n=2 if i==5 else 0
  html.append(f'<td data-date="{day}" id="day{i}" data-level="{1 if n else 0}"></td><tool-tip for="day{i}">{n} contributions on a date.</tool-tip>')
 return ''.join(html)

def snapshot(calendar=None):
 return {'schema':1,'generated_at':'2026-12-12T00:00:00+00:00','public_repositories':7,'original_public_repositories':7,'public_stars':None,'language_bytes':{},'primary_language_repositories':{'Python':6,'TypeScript':1},'calendar':calendar}
class CalendarTests(unittest.TestCase):
 def test_exact_counts_from_tooltips(self):
  parser=m.Calendar();parser.feed(fixture());rows=parser.observations(date(2026,12,12));self.assertEqual(sum(row['count'] for row in rows),2);self.assertEqual(len(rows),300)
 def test_missing_tooltip_does_not_become_zero(self):
  parser=m.Calendar();parser.feed(fixture().replace('<tool-tip for="day0">0 contributions on a date.</tool-tip>',''))
  with self.assertRaises(ValueError):parser.observations(date(2026,12,12))
 def test_changed_tooltip_is_rejected(self):
  with self.assertRaises(ValueError):m.Calendar().feed('<td data-date="2026-01-01" id="d" data-level="0"></td><tool-tip for="d">Unknown</tool-tip>')
 def test_future_dates_are_not_counted(self):
  parser=m.Calendar();parser.feed(fixture(365));rows=parser.observations(date(2026,12,12));self.assertEqual(rows[-1]['date'],'2026-12-12');self.assertEqual(len(rows),346)
 def test_incomplete_calendar_rejected(self):
  parser=m.Calendar();parser.feed(fixture(20))
  with self.assertRaises(ValueError):parser.observations(date(2026,12,12))
 def test_unknown_calendar_renders_unavailable(self):
  svg=m.render_calendar(snapshot());self.assertIn('UNAVAILABLE',svg);self.assertNotIn('0 OBSERVED',svg)
 def test_no_calendar_does_not_invent_metric(self):
  self.assertIn('Unavailable',m.render_activity(snapshot()))
 def test_initial_chart_is_labelled_repository_count(self):
  svg=m.render_activity(snapshot());self.assertIn('REPOSITORY COUNT',svg);self.assertIn('Python 6 repos',svg);self.assertNotIn('85.7%',svg)
 def test_bytes_chart_is_separate_semantics(self):
  data=snapshot();data['language_bytes']={'Python':30,'TypeScript':70};svg=m.render_activity(data);self.assertIn('LANGUAGE BYTES',svg);self.assertIn('Python 30.0%',svg)
 def test_language_names_are_escaped(self):
  data=snapshot();data['primary_language_repositories']={'<script>':1};self.assertNotIn('<script>',m.render_activity(data));self.assertIn('&lt;script&gt;',m.render_activity(data))
 def test_calendar_motion_has_static_reduced_motion(self):
  parser=m.Calendar();parser.feed(fixture());data=snapshot(parser.observations(date(2026,12,12)));svg=m.render_calendar(data);self.assertIn('prefers-reduced-motion',svg);self.assertIn('2 OBSERVED CONTRIBUTIONS',svg)
 def test_failure_retains_existing_snapshot(self):
  with tempfile.TemporaryDirectory() as folder:
   root=Path(folder);(root/'data').mkdir();file=root/'data/github-activity.json';file.write_text('existing')
   with patch.object(m,'ROOT',root),patch.object(m,'collect',side_effect=OSError('Network unavailable')):
    with self.assertRaises(OSError):m.main()
   self.assertEqual(file.read_text(),'existing')
 def test_token_not_used_outside_actions(self):
  class Response:
   def __enter__(self):return self
   def __exit__(self,*args):pass
   def read(self,size):return b'{}'
  with patch.dict(m.os.environ,{'GITHUB_TOKEN':'isolated-fixture-value','GITHUB_ACTIONS':'false'}),patch.object(m.urllib.request,'urlopen',return_value=Response()) as call:
   m.request('https://api.github.com/users/rafeek0786',api=True);self.assertNotIn('Authorization',call.call_args.args[0].headers)
 def test_duplicate_calendar_dates_rejected(self):
  parser=m.Calendar();parser.feed(fixture());parser.feed('<td data-date="2026-01-01" id="duplicate" data-level="0"></td><tool-tip for="duplicate">No contributions on a date.</tool-tip>')
  with self.assertRaises(ValueError):parser.observations(date(2026,12,12))
 def test_private_repository_response_is_refused(self):
  with patch.object(m,'api',return_value=[{'private':True,'owner':{'login':'rafeek0786'},'name':'fixture'}]):
   with self.assertRaisesRegex(ValueError,'public'):m.collect()
 def test_cross_owner_response_is_refused(self):
  with patch.object(m,'api',return_value=[{'private':False,'owner':{'login':'other-owner'},'name':'fixture'}]):
   with self.assertRaisesRegex(ValueError,'public'):m.collect()
if __name__=='__main__':unittest.main()
