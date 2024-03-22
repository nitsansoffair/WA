import unittest

from Experiment.Experiment import Experiment

class ExperimentTest(unittest.TestCase):
    def test_sort_pairs(self):
        experiment = Experiment()
        pairs = experiment.map_to_pairs([4, 3, 2, 1], [4, 3, 2, 1])
        index_min = experiment.get_min_index(pairs, 0)
        self.assertEqual(True, index_min == 3)
        self.assertEqual(True, pairs == [[4, 4], [3, 3], [2, 2], [1, 1]])
        sorted_pairs = experiment.sort_pairs(pairs)
        self.assertEqual(True, sorted_pairs == ([1, 2, 3, 4], [1, 2, 3, 4]))

if __name__ == '__main__':
    unittest.main()
