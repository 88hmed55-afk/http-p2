import unittest
import threading
import time
import json
import urllib.request
from app import run

class TestApp(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.port = 8766
        cls.server_thread = threading.Thread(target=run, args=(cls.port,), daemon=True)
        cls.server_thread.start()
        time.sleep(1)

    def test_health(self):
        with urllib.request.urlopen(f'http://localhost:{self.port}/health') as response:
            self.assertEqual(response.status, 200)
            self.assertEqual(json.loads(response.read()), {"status": "ok"})

    def test_sum_valid(self):
        data = json.dumps({"numbers": [1, 2, 3]}).encode('utf-8')
        req = urllib.request.Request(f'http://localhost:{self.port}/sum', data=data, method='POST')
        with urllib.request.urlopen(req) as response:
            self.assertEqual(response.status, 200)
            self.assertEqual(json.loads(response.read()), {"sum": 6})

    def test_sum_empty(self):
        data = json.dumps({"numbers": []}).encode('utf-8')
        req = urllib.request.Request(f'http://localhost:{self.port}/sum', data=data, method='POST')
        with urllib.request.urlopen(req) as response:
            self.assertEqual(response.status, 200)
            self.assertEqual(json.loads(response.read()), {"sum": 0})

    def test_sum_invalid_type(self):
        data = json.dumps({"numbers": [1, "a"]}).encode('utf-8')
        req = urllib.request.Request(f'http://localhost:{self.port}/sum', data=data, method='POST')
        with self.assertRaises(urllib.error.HTTPError) as cm:
            urllib.request.urlopen(req)
        self.assertEqual(cm.exception.code, 400)
        self.assertIn("error", json.loads(cm.exception.read()))

    def test_sum_not_a_list(self):
        data = json.dumps({"numbers": "not a list"}).encode('utf-8')
        req = urllib.request.Request(f'http://localhost:{self.port}/sum', data=data, method='POST')
        with self.assertRaises(urllib.error.HTTPError) as cm:
            urllib.request.urlopen(req)
        self.assertEqual(cm.exception.code, 400)
        self.assertIn("error", json.loads(cm.exception.read()))

if __name__ == '__main__':
    unittest.main()