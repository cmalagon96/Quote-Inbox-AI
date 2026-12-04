import unittest

from quote_inbox.mail.fake import FakeMailClient
from tests.sample_messages import ALL_MESSAGES


class TestListMessage(unittest.TestCase):

    def test_all_list_message(self):
        client = FakeMailClient(ALL_MESSAGES)
        result = client.list_messages()
        self.assertEqual(result, ALL_MESSAGES)

    def test_empty_list_message(self):
        client = FakeMailClient([])
        result = client.list_messages()
        self.assertEqual(result, [])

    def test_appended_list_message(self):
        original = list(ALL_MESSAGES)
        client = FakeMailClient(original)
        result = client.list_messages()
        result.append("new_message")
        second_result = client.list_messages()
        self.assertEqual(second_result, ALL_MESSAGES)
