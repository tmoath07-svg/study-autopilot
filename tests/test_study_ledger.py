import json, tempfile, unittest
from pathlib import Path
from tools.study_ledger import add, update, list_tasks, paths

class LedgerTests(unittest.TestCase):
    def setUp(self): self.tmp = tempfile.TemporaryDirectory(); self.root = Path(self.tmp.name)
    def tearDown(self): self.tmp.cleanup()
    def test_add_and_list(self):
        t = add(self.root, "Math worksheet", "homework", "Math", "2026-12-24")
        self.assertEqual(t["status"], "not_started")
        self.assertEqual(list_tasks(self.root)[0]["id"], t["id"])
    def test_status_update_and_audit(self):
        t = add(self.root, "Science", "project")
        updated = update(self.root, t["id"], "draft_prepared", "Outline saved")
        self.assertEqual(updated["status"], "draft_prepared")
        _, event_path = paths(self.root)
        events = [json.loads(x) for x in event_path.read_text(encoding="utf-8").splitlines()]
        self.assertEqual([e["action"] for e in events], ["created", "status_changed"])
        self.assertEqual(events[-1]["details"]["to"], "draft_prepared")
    def test_invalid_status_rejected(self):
        t = add(self.root, "Reading", "lesson")
        with self.assertRaises(ValueError): update(self.root, t["id"], "done")
    def test_unknown_task_rejected(self):
        with self.assertRaises(KeyError): update(self.root, "missing", "blocked")

if __name__ == "__main__": unittest.main()
