"""Smoke tests for the demo repo."""

import sys
import unittest
from unittest import mock

# The demo repo has no external SDK packages installed; provide lightweight stubs
# so ``import sample_app`` succeeds without openai/anthropic/langchain.
for _name in ("openai", "anthropic", "langchain_openai"):
    _mod = type(sys)("fake")
    _mod.OpenAI = mock.Mock
    _mod.Anthropic = mock.Mock
    _mod.ChatOpenAI = mock.Mock
    sys.modules[_name] = _mod

import sample_app


class TestSampleApp(unittest.TestCase):
    def test_helper(self):
        self.assertEqual(sample_app.helper(3), 6)

    @mock.patch("sample_app.client.chat.completions.create")
    def test_classify_returns_string(self, mock_create):
        mock_create.return_value.choices[0].message.content = "classified"
        self.assertEqual(sample_app.classify("hi"), "classified")


if __name__ == "__main__":
    unittest.main()
