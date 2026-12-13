import unittest
from sql_null_safe_antijoin_witness import run
fixture = {'left': [1, 2], 'right': [1, None]}
class DomainTests(unittest.TestCase):
    def test_domain_result(self):
        self.assertEqual(run(fixture), {'not_in_ids': [], 'not_exists_ids': [1]})
    def test_boundary(self):
        self.assertEqual(run({'left': [1, None], 'right': []}), {'not_in_ids': [0, 1], 'not_exists_ids': [0, 1]})
