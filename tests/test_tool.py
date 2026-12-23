import unittest

from tool import search, read


class ToolTest(unittest.TestCase):
    def test_examples_and_edge_cases(self):
        data = read('workflows.json')
        self.assertEqual(len(data), 90)
        self.assertEqual(len({r['industry'] for r in data}), 9)
        self.assertEqual(len(search(data, 'MANUFACTURING')), 10)
        self.assertEqual(search(data, 'manufacturing', 'scrap rate')[0]['kpi'], 'Scrap rate')
        self.assertEqual(search(data, 'healthcare', 'scrap rate'), [])
        with self.assertRaises(ValueError):
            search(data + [data[0]])

    def test_index(self):
        rows = read('2027/index.json')
        method = read('2027/method.json')
        self.assertEqual(len(rows),90)
        self.assertEqual(rows, read('workflows.json'))
        for row in rows:
            self.assertEqual(len(row), 23)
            self.assertTrue({'firstStep','validation'}.isdisjoint(row))
            self.assertEqual(row['version'], '2027.1')
            self.assertEqual(row['source_url'], 'https://thinkingforward.ai/' + row['id'] + '/')
        self.assertEqual([x['source_url'] for x in rows],[x['source_url'] for x in read('workflows.json')])
        self.assertEqual(sum(method['weights']),100)
        for row in rows:
            score = 0
            for key, weight in zip(method['fields'],method['weights']):
                value = row[key]
                self.assertIn(value,(1,2,3))
                if key in ('Implementation complexity','Regulatory risk'):
                    value = 4-value
                score += weight*(value-1)/2
            self.assertEqual(row['index'],score)
