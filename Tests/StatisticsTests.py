import unittest
from datetime import datetime
from Experiment.Statistics import Statistics


class StatisticsTests(unittest.TestCase):
    def test_init_stats(self):
        statistics = Statistics()
        statistics.init_stats()
        start = datetime.now()
        self.assertEqual(True, statistics.start_time.hour == start.hour)
        self.assertEqual(True, statistics.start_time.minute == start.minute)
        self.assertEqual(True, abs(statistics.start_time.second - start.second) < 5)
        self.assertEqual(True, statistics.cpu_time == 0)
        self.assertEqual(True, statistics.nodes_generated == 0)
        self.assertEqual(True, statistics.prunings == 0)
        self.assertEqual(True, statistics.table_hits_1 == 0)
        self.assertEqual(True, statistics.table_hits_2 == 0)
        self.assertEqual(True, statistics.heuristics_values_nstates_1 == {})
        self.assertEqual(True, statistics.heuristics_values_nstates_2 == {})

    def test_time_to_seconds(self):
        statistics = Statistics()
        start = datetime.now()
        seconds = start.hour * 60 ** 2 + start.minute * 60 + start.second
        self.assertEqual(True, seconds == statistics.time_to_seconds(start))

    def test_inc_table_hits_2(self):
        statistics = Statistics()
        statistics.inc_table_hits_2()
        self.assertEqual(True, statistics.table_hits_2 == 1)

    def test_inc_table_hits_1(self):
        statistics = Statistics()
        statistics.inc_table_hits_1()
        self.assertEqual(True, statistics.table_hits_1 == 1)

    def test_inc_nodes_generated(self):
        statistics = Statistics()
        statistics.inc_nodes_generated()
        self.assertEqual(True, statistics.nodes_generated == 1)

    def test_inc_prunings(self):
        statistics = Statistics()
        statistics.inc_prunings()
        self.assertEqual(True, statistics.prunings == 1)

    def test_save_heuristics_values_1(self):
        statistics = Statistics()
        state1 = [1, 2, 3]
        state2 = [1, 3, 2]
        state3 = [3, 1, 2]
        value1 = 3
        value2 = 2
        statistics.save_heuristics_values_1(state1, value1)
        statistics.save_heuristics_values_1(state2, value1)
        statistics.save_heuristics_values_1(state3, value2)
        self.assertEqual(True, statistics.heuristics_values_nstates_1[value1] == [state1, state2])
        self.assertEqual(True, statistics.heuristics_values_nstates_1[value2] == [state3])

    def test_save_heuristics_values_2(self):
        statistics = Statistics()
        state1 = [1, 2, 3]
        state2 = [1, 3, 2]
        state3 = [3, 1, 2]
        value1 = 3
        value2 = 2
        statistics.save_heuristics_values_2(state1, value1)
        statistics.save_heuristics_values_2(state2, value1)
        statistics.save_heuristics_values_2(state3, value2)
        self.assertEqual(True, statistics.heuristics_values_nstates_2[value1] == [state1, state2])
        self.assertEqual(True, statistics.heuristics_values_nstates_2[value2] == [state3])

    def test_get_heuristics_values_1(self):
        statistics = Statistics()
        state1 = [1, 2, 3]
        state2 = [1, 3, 2]
        state3 = [3, 1, 2]
        value1 = 3
        value2 = 2
        statistics.save_heuristics_values_1(state1, value1)
        statistics.save_heuristics_values_1(state2, value1)
        statistics.save_heuristics_values_1(state3, value2)
        values = statistics.get_heuristics_values_1()
        self.assertEqual(True, values[value1] == 2)
        self.assertEqual(True, values[value2] == 1)

    def test_get_heuristics_values_2(self):
        statistics = Statistics()
        state1 = [1, 2, 3]
        state2 = [1, 3, 2]
        state3 = [3, 1, 2]
        value1 = 3
        value2 = 2
        statistics.save_heuristics_values_2(state1, value1)
        statistics.save_heuristics_values_2(state2, value1)
        statistics.save_heuristics_values_2(state3, value2)
        values = statistics.get_heuristics_values_2()
        self.assertEqual(True, values[value1] == 2)
        self.assertEqual(True, values[value2] == 1)

    def test_heuristics_values_string(self):
        statistics = Statistics()
        state1 = [1, 2, 3]
        state2 = [1, 3, 2]
        state3 = [3, 1, 2]
        value1 = 3
        value2 = 2
        statistics.save_heuristics_values_2(state1, value1)
        statistics.save_heuristics_values_2(state2, value1)
        statistics.save_heuristics_values_2(state3, value2)
        values = statistics.get_heuristics_values_2()
        string = statistics.heuristics_values_string(values)
        string2 = f"value: 3, states: 2\n" \
                  f"value: 2, states: 1\n"
        self.assertEqual(True, string == string2)

if __name__ == '__main__':
    unittest.main()
