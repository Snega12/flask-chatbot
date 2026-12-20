import unittest
from app import app, socketio


class ChatTests(unittest.TestCase):
    def test_home(self):
        response = app.test_client().get("/")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Ask a question", response.data)

    def test_answers_and_isolation(self):
        client = socketio.test_client(app)
        other = socketio.test_client(app)
        self.addCleanup(client.disconnect)
        self.addCleanup(other.disconnect)
        for message, expected in [
            ("What FLAVORS do you have?", "Mango"),
            ("What are your hours?", "10 AM"),
            ("Do you offer delivery?", "collected"),
            ("Will it rain tomorrow?", "Sorry"),
            (None, "Sorry"),
        ]:
            with self.subTest(message=message):
                client.emit("message", message)
                events = client.get_received()
                self.assertEqual(len(events), 1)
                self.assertEqual(events[0]["name"], "response")
                self.assertIn(expected, events[0]["args"][0])
                self.assertEqual(other.get_received(), [])
