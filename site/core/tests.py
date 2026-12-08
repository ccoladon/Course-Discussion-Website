from django.test import TestCase

from core.text import looks_like_spam


class LooksLikeSpamTests(TestCase):
    def test_normal_message_is_allowed(self):
        self.assertFalse(looks_like_spam("Does anyone have notes for lecture 3?"))

    def test_few_links_are_allowed(self):
        self.assertFalse(
            looks_like_spam("Slides: https://example.com/a and https://example.com/b")
        )

    def test_many_links_are_rejected(self):
        body = " ".join(f"https://example.com/{index}" for index in range(5))
        self.assertTrue(looks_like_spam(body))

    def test_short_all_caps_is_allowed(self):
        self.assertFalse(looks_like_spam("CS 101"))
        self.assertFalse(looks_like_spam("FINAL EXAM"))

    def test_long_all_caps_is_rejected(self):
        self.assertTrue(looks_like_spam("BUY MY ESSAY SERVICE TODAY CHEAP AND FAST"))
