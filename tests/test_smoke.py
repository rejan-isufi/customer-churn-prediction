from pathlib import Path
import unittest
from streamlit.testing.v1 import AppTest

class SmokeTest(unittest.TestCase):
    def test_demo_model(self):
        app = AppTest.from_file(str(Path(__file__).resolve().parents[1] / "app.py"), default_timeout=120).run()
        self.assertEqual(len(app.exception), 0)
        metrics = {m.label: m.value for m in app.metric}
        self.assertIn("Held-out ROC-AUC", metrics)
        self.assertTrue(0 <= float(metrics["Held-out ROC-AUC"]) <= 1)
        self.assertIn("Estimated churn probability", metrics)

if __name__ == "__main__":
    unittest.main()
