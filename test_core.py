# Created and owned by Shoukhin.
import unittest,json,copy,tempfile
from pathlib import Path
from unittest.mock import patch
from core import run
E=json.loads(Path(__file__).with_name("example.json").read_text())
class Tests(unittest.TestCase):
    def test_private(self):
        self.assertEqual(run(E)["status"]["privacyStatus"],"private")
    def test_kids(self):
        self.assertFalse(run(E)["status"]["selfDeclaredMadeForKids"])
    def test_title(self):
        self.assertRaises(ValueError,run,dict(E,title="x"*101))
    def test_privacy(self):
        self.assertRaises(ValueError,run,dict(E,privacy="public"))
    def test_tags(self):
        self.assertRaises(ValueError,run,dict(E,tags=["x"*100]*6))
    def test_mock_upload(self):
        from unittest.mock import MagicMock
        from core import upload
        with tempfile.TemporaryDirectory() as td:
            p=Path(td)/"video.mp4";p.write_bytes(b"test");c=MagicMock();req=c.videos.return_value.insert.return_value;req.execute.return_value={"id":"demo-id"};self.assertEqual(upload(E,p,c,MagicMock())["video_id"],"demo-id");self.assertEqual(c.videos.return_value.insert.call_args.kwargs["body"]["status"]["privacyStatus"],"private");req.execute.assert_called_once_with(num_retries=0)
