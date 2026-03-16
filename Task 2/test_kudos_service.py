import tempfile
import unittest
from pathlib import Path

from kudos_service import KudosService


class KudosServiceTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.db_path = Path(self.temp_dir.name) / "test_kudos.db"
        self.service = KudosService(self.db_path)
        self.service.initialize()

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_initialize_creates_seed_users(self):
        users = self.service.list_users()
        self.assertGreaterEqual(len(users), 5)

    def test_create_kudos_defaults_to_visible(self):
        self.service.create_kudos("u1", "u2", "Thanks for the quick help on the release.")
        all_kudos = self.service.list_all_kudos()
        self.assertEqual(len(all_kudos), 1)
        self.assertEqual(all_kudos[0]["is_visible"], 1)

    def test_hidden_kudos_disappears_from_public_feed(self):
        self.service.create_kudos("u1", "u2", "Great job running the customer workshop.")
        kudos_id = self.service.list_all_kudos()[0]["id"]
        self.service.hide_kudos(kudos_id)

        visible = self.service.list_visible_kudos()
        all_kudos = self.service.list_all_kudos()

        self.assertEqual(visible, [])
        self.assertEqual(all_kudos[0]["is_visible"], 0)

    def test_delete_kudos_removes_row(self):
        self.service.create_kudos("u1", "u2", "Thanks for covering the incident handoff.")
        kudos_id = self.service.list_all_kudos()[0]["id"]
        self.service.delete_kudos(kudos_id)
        self.assertEqual(self.service.list_all_kudos(), [])

    def test_prevents_self_kudos(self):
        with self.assertRaises(ValueError):
            self.service.create_kudos("u1", "u1", "I did great.")

    def test_rejects_empty_message(self):
        with self.assertRaises(ValueError):
            self.service.create_kudos("u1", "u2", "   ")


if __name__ == "__main__":
    unittest.main(verbosity=2)
