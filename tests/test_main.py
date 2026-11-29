import tempfile, unittest
from pathlib import Path
from main import read_opml, merge_files, write_opml
class OpmlTests(unittest.TestCase):
    def test_merge_deduplicates(self):
        with tempfile.TemporaryDirectory() as d:
            a=Path(d)/'a.xml'; b=Path(d)/'b.xml'; out=Path(d)/'out.xml'
            a.write_text('<opml><body><outline text="A" xmlUrl="https://a.test/rss"/></body></opml>')
            b.write_text('<opml><body><outline text="A again" xmlUrl="https://a.test/rss"/><outline text="B" xmlUrl="https://b.test/rss"/></body></opml>')
            feeds,notes=merge_files([a,b]); self.assertEqual(len(feeds),2); write_opml(feeds,out); self.assertEqual(len(read_opml(out)[0]),2)
    def test_bad_root(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'bad.xml'; p.write_text('<rss/>')
            with self.assertRaises(ValueError): read_opml(p)
if __name__=='__main__': unittest.main()
