import os
import unittest
from pathlib import Path
from unittest.mock import patch

from streamlit.testing.v1 import AppTest

from src.theme import agent_cards, detect_verdict, hero


APP_PATH = Path(__file__).resolve().parents[1] / "app.py"


class ThemeTests(unittest.TestCase):
    def test_verdict_labels_preserve_legacy_detection(self):
        for memo, expected in (
            ("Pursue", ("go", "Pursue")),
            ("Pivot", ("pivot", "Pivot")),
            ("Pass", ("pass", "Pass")),
            ("\U0001f7e2", ("go", "Pursue")),
            ("\U0001f7e1", ("pivot", "Pivot")),
            ("\U0001f534", ("pass", "Pass")),
            ("No recommendation yet", None),
        ):
            with self.subTest(memo=memo):
                self.assertEqual(detect_verdict(memo), expected)

    def test_agent_cards_show_text_statuses(self):
        with patch("src.theme.st.markdown") as markdown:
            agent_cards(active="skeptic", done={"optimist"})
        html = markdown.call_args.args[0]
        self.assertIn('class="agent done"', html)
        self.assertIn('class="agent active"', html)
        for label in ("Complete", "In progress", "Ready"):
            self.assertIn(label, html)

    def test_hero_distinguishes_api_key_states(self):
        for configured, label in (
            (True, "Gemini configured"),
            (False, "API key required"),
        ):
            with self.subTest(configured=configured):
                with patch("src.theme.st.markdown") as markdown:
                    hero(gemini_ok=configured)
                self.assertIn(label, markdown.call_args.args[0])


class AppTests(unittest.TestCase):
    def setUp(self):
        self.env_patch = patch.dict(os.environ, {"GEMINI_API_KEY": ""})
        self.env_patch.start()
        self.addCleanup(self.env_patch.stop)

    def new_app(self):
        return AppTest.from_file(str(APP_PATH), default_timeout=30)

    def test_missing_api_key_disables_validation(self):
        app = self.new_app().run()
        self.assertFalse(app.exception)
        self.assertEqual(app.sidebar.title[0].value, "Settings")
        self.assertEqual(app.button[0].label, "Validate idea")
        self.assertTrue(app.button[0].disabled)
        self.assertEqual(app.expander[0].label, "Example ideas")

    def test_configured_api_key_enables_validation(self):
        with patch.dict(os.environ, {"GEMINI_API_KEY": "test-key"}):
            app = self.new_app().run()
        self.assertFalse(app.exception)
        self.assertFalse(app.button[0].disabled)

    def test_results_and_downloads_render(self):
        app = self.new_app()
        app.session_state["current_idea"] = "Music education"
        app.session_state["bull_md"] = "Customer demand"
        app.session_state["bear_md"] = "Distribution risks"
        app.session_state["memo_md"] = "# Validation Memo\n\n## Verdict\n\nPursue"
        app.run()
        self.assertFalse(app.exception)
        self.assertFalse(app.error)
        self.assertEqual(
            [tab.label for tab in app.tabs],
            ["Decision memo", "Bull case", "Bear case"],
        )
        self.assertEqual(
            [button.label for button in app.get("download_button")],
            ["Markdown", "PDF"],
        )

    def test_history_selection_restores_results(self):
        app = self.new_app()
        app.session_state["history"] = [{
            "idea": "Music education",
            "bull_md": "Customer demand",
            "bear_md": "Distribution risks",
            "memo_md": "# Memo\n\nPivot",
            "memo_path": "",
        }]
        app.run()
        self.assertEqual(app.sidebar.button[0].label, "Music education")
        app.sidebar.button[0].click().run()
        self.assertFalse(app.exception)
        self.assertEqual(app.session_state["current_idea"], "Music education")
        self.assertEqual(app.session_state["bear_md"], "Distribution risks")
        self.assertEqual(len(app.tabs), 3)

    def test_error_message_remains_visible(self):
        app = self.new_app()
        app.session_state["error_msg"] = "Research service unavailable"
        app.run()
        self.assertFalse(app.exception)
        self.assertEqual(
            app.error[0].value, "Last run failed: Research service unavailable",
        )


if __name__ == "__main__":
    unittest.main()
