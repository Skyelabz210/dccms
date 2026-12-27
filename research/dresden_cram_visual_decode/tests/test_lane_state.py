import json
import os
import subprocess
import sys
import tempfile
import unittest

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(R, 'tools'))
import lane_state as LS  # noqa: E402


class TestLaneState(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        os.makedirs(os.path.join(self.tmp, 'briefs'))
        os.makedirs(os.path.join(self.tmp, 'sections', 'sx', 'pages'))
        os.makedirs(os.path.join(self.tmp, 'sections', 'sx', 'audit'))
        os.makedirs(os.path.join(self.tmp, 'sections', 'sx', 'chunk_returns'))
        with open(os.path.join(self.tmp, 'briefs', 'plan.json'), 'w') as fh:
            json.dump({'lanes': [{'id': 'SX', 'dir': 'sx', 'chunks': [[1, 2], [3, 4], [5]]}]}, fh)

    def _page(self, pdf, status, md):
        with open(os.path.join(self.tmp, 'sections', 'sx', 'pages', 'pdf_%02d.json' % pdf), 'w') as fh:
            json.dump({'pdf': pdf, 'status': status}, fh)
        if md:
            open(os.path.join(self.tmp, 'sections', 'sx', 'pages', 'pdf_%02d.md' % pdf), 'w').write('x')

    def test_empty_lane_is_all_todo(self):
        st = LS.lane_state(self.tmp, LS.load_plan(self.tmp)[0])
        self.assertEqual([c['todo'] for c in st['chunks']], [[1, 2], [3, 4], [5]])
        self.assertTrue(st['chunks'][0]['audit_done'])      # the first chunk has no audit
        self.assertFalse(st['chunks'][1]['audit_done'])

    def test_states_and_done(self):
        self._page(1, 'done', True)
        self._page(2, 'done', False)     # record finished, report not written
        self._page(3, 'partial', True)
        self._page(4, 'read', False)
        st = LS.lane_state(self.tmp, LS.load_plan(self.tmp)[0])
        c1, c2, c3 = st['chunks']
        self.assertEqual(c1['page_states'], {'1': 'done', '2': 'done_no_md'})
        self.assertEqual(c1['todo'], [2])
        self.assertFalse(c1['done'])
        self.assertEqual(c2['page_states'], {'3': 'partial', '4': 'read'})
        self.assertEqual(c3['page_states'], {'5': 'none'})

    def test_chunk_done_and_audit_flag(self):
        self._page(3, 'done', True)
        self._page(4, 'done', True)
        open(os.path.join(self.tmp, 'sections', 'sx', 'audit', 'audit_chunk_2_result.json'), 'w').write('{}')
        st = LS.lane_state(self.tmp, LS.load_plan(self.tmp)[0])
        self.assertTrue(st['chunks'][1]['done'])
        self.assertTrue(st['chunks'][1]['audit_done'])

    def test_corrupt_page_json_counts_as_survey(self):
        with open(os.path.join(self.tmp, 'sections', 'sx', 'pages', 'pdf_01.json'), 'w') as fh:
            fh.write('{ not json')
        self.assertEqual(LS.page_state(os.path.join(self.tmp, 'sections', 'sx'), 1), 'survey')

    def test_cli_plan_is_json(self):
        out = subprocess.run([sys.executable, '-I', os.path.join(R, 'tools', 'lane_state.py'), 'plan', '--root', self.tmp],
                             capture_output=True, text=True)
        self.assertEqual(out.returncode, 0, out.stderr)
        d = json.loads(out.stdout)
        self.assertEqual(d['lanes'][0]['id'], 'SX')

    def test_real_plan_covers_every_page_once(self):
        lanes = LS.load_plan(R)
        pages = [p for l in lanes for c in l['chunks'] for p in c]
        self.assertEqual(sorted(pages), list(range(1, 79)))


if __name__ == '__main__':
    unittest.main()
