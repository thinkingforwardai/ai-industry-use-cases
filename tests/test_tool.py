import unittest

from tool import search, read


class ToolTest(unittest.TestCase):
    def test_examples_and_edge_cases(self):
        data = read('workflows.json')
        self.assertEqual(len(data), 70)
        self.assertEqual(len({r['industry'] for r in data}), 7)
        self.assertEqual(len(search(data, 'MANUFACTURING')), 10)
        self.assertEqual(search(data, 'manufacturing', 'scrap rate')[0]['kpi'], 'Scrap rate')
        self.assertEqual(search(data, 'healthcare', 'scrap rate'), [])
        with self.assertRaises(ValueError):
            search(data + [data[0]])
