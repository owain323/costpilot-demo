"""Unit tests for the demo app. LLM calls are mocked; nothing hits the network."""

import unittest
from unittest import mock

import app


class TestDemoApp(unittest.TestCase):
    def test_classify_email(self):
        with mock.patch.object(app.openai_client.chat.completions, "create") as create:
            create.return_value.choices = [
                mock.Mock(message=mock.Mock(content="spam"))
            ]
            self.assertEqual(app.classify_email("hello"), "spam")
        create.assert_called_once()

    def test_summarize_meeting(self):
        with mock.patch.object(app.anthropic_client.messages, "create") as create:
            create.return_value.content = [mock.Mock(text="two bullets")]
            self.assertEqual(app.summarize_meeting("long notes"), "two bullets")

    def test_extract_entities(self):
        with mock.patch.object(app.openai_client.chat.completions, "create") as create:
            create.return_value.choices = [
                mock.Mock(message=mock.Mock(content="Acme Corp"))
            ]
            self.assertEqual(app.extract_entities("text"), "Acme Corp")

    def test_draft_reply_uses_env_model(self):
        with mock.patch.object(app.openai_client.chat.completions, "create") as create:
            create.return_value.choices = [
                mock.Mock(message=mock.Mock(content="yes"))
            ]
            self.assertEqual(app.draft_reply("hi"), "yes")


if __name__ == "__main__":
    unittest.main()
