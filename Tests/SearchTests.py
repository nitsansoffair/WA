import unittest

from Experiment.Statistics import Statistics
from Search.Search import Search
from State.PancakesState import PancakesState

FOUND = -1
NOT_FOUND = -2
class SearchTests(unittest.TestCase):
    def test_ida_star1(self):
        state = PancakesState(state_array=[3, 2, 1, 0], g=0, parent=None, lev=0, n_pancakes=4)
        search = Search()
        path, bound = search.ida_star(state)
        self.assertEqual(True, path == [state], bound == 0)

    def test_ida_star2(self):
        state2 = PancakesState(state_array=[3, 2, 0, 1], g=0, parent=None, lev=0, n_pancakes=4)
        search2 = Search()
        path2, bound2 = search2.ida_star(state2)
        expands, _ = state2.expand()
        self.assertEqual(True, state2.equal_arrays(path2[1].state_array, expands[2].state_array))
        self.assertEqual(True, state2.equal_arrays(path2[0].state_array, state2.state_array))
        self.assertEqual(True, bound2 == 1)

    def test_ida_star3(self):
        state3 = PancakesState(state_array=[3, 0, 2, 1], g=0, parent=None, lev=0, n_pancakes=4)
        search3 = Search()
        path3, bound3 = search3.ida_star(state3)
        expands, _ = state3.expand()
        expands2, _ = expands[2].expand()
        self.assertEqual(True, state3.equal_arrays(path3[0].state_array, state3.state_array))
        self.assertEqual(True, state3.equal_arrays(path3[1].state_array, expands[2].state_array))
        self.assertEqual(True, state3.equal_arrays(path3[2].state_array, expands2[1].state_array))
        self.assertEqual(True, bound3 == 2)

    def test_string_path(self):
        state = PancakesState(state_array=[3, 2, 1, 0], g=0, parent=None, lev=0, n_pancakes=4)
        search = Search()
        path, bound = search.ida_star(state)
        string_path = search.string_path(path, bound)
        string = f"bound: 0, path: 	3 2 1 0 "
        self.assertEqual(True, string_path == string)

        state2 = PancakesState(state_array=[3, 2, 0, 1], g=0, parent=None, lev=0, n_pancakes=4)
        search2 = Search()
        path2, bound2 = search2.ida_star(state2)
        string_path2 = search2.string_path(path2, bound2)
        string2 = f"bound: 1, path: 	3 2 0 1 	3 2 1 0 "
        self.assertEqual(True, string_path2 == string2)

        state3 = PancakesState(state_array=[3, 0, 2, 1], g=0, parent=None, lev=0, n_pancakes=4)
        search3 = Search()
        path3, bound3 = search3.ida_star(state3)
        string_path3 = search3.string_path(path3, bound3)
        string3 = f"bound: 2, path: 	3 0 2 1 	3 0 1 2 	3 2 1 0 "
        self.assertEqual(True, string_path3 == string3)

    def test_search1(self):
        state = PancakesState(state_array=[3, 2, 1, 0], g=0, parent=None, lev=0, n_pancakes=4)
        search = Search()
        bound = state.heuristics()
        path = [state]
        t, _ = search.search(path, 0, bound)
        self.assertEqual(True, t == FOUND)

    def test_search2(self):
        state2 = PancakesState(state_array=[3, 2, 0, 1], g=0, parent=None, lev=0, n_pancakes=4)
        search2 = Search()
        bound2 = state2.heuristics()
        path2 = [state2]
        t2, _ = search2.search(path2, state2.cost(), bound2)
        self.assertEqual(True, t2 == FOUND)

    def test_search3(self):
        state3 = PancakesState(state_array=[3, 2, 1, 0], g=0, parent=None, lev=0, n_pancakes=4)
        search3 = Search()
        bound3 = state3.heuristics(gap_heuristics=True, minus=0)
        path3 = [state3]
        t3, path = search3.search(path=path3, g=0, bound=bound3, gap_heuristics=True, minus=0)
        self.assertEqual(True, t3 == FOUND)
        self.assertEqual(True, len(path) == 1)

    def test_search4(self):
        state3 = PancakesState(state_array=[3, 0, 2, 1], g=0, parent=None, lev=0, n_pancakes=4)
        search3 = Search()
        path3 = [state3]
        bound4 = 0
        cost4 = 1
        t4, path = search3.search(path3, state3.cost(), bound4)
        self.assertEqual(True, len(path) == cost4)

    def test_bfs_search(self):
        state = PancakesState(state_array=[3, 2, 1, 0], g=0, parent=None, lev=0, n_pancakes=4)
        search = Search()
        state2 = search.bfs_search(state)
        self.assertEqual(True, state2.is_goal())
        self.assertEqual(True, state2.equal_arrays(state2.state_array, [3, 2, 1, 0]))
        self.assertEqual(True, state2.level() == 0)

        state3 = PancakesState(state_array=[3, 2, 0, 1], g=0, parent=None, lev=0, n_pancakes=4)
        search2 = Search()
        state4 = search2.bfs_search(state3)
        self.assertEqual(True, state4.is_goal())
        self.assertEqual(True, state4.equal_arrays(state4.state_array, [3, 2, 1, 0]))
        self.assertEqual(True, state4.level() == 1)

        state5 = PancakesState(state_array=[3, 0, 2, 1], g=0, parent=None, lev=0, n_pancakes=4)
        search3 = Search()
        state6 = search3.bfs_search(state5)
        self.assertEqual(True, state6.is_goal())
        self.assertEqual(True, state6.equal_arrays(state6.state_array, [3, 2, 1, 0]))
        self.assertEqual(True, state6.level() == 2)

    def test_get_min(self):
        state = PancakesState(state_array=[3, 2, 1, 0], g=0, parent=None, lev=0, n_pancakes=4)
        state3 = PancakesState(state_array=[3, 1, 0, 2], g=0, parent=None, lev=0, n_pancakes=4)
        states, _ = state.expand()
        state2 = states[0]
        open = [state, state2]
        open2 = [state, state2, state3]
        search = Search()
        state_min = search.get_min(open)
        state_min2 = search.get_min(open2)
        self.assertEqual(True, state_min == state)
        self.assertEqual(True, state_min2 == state)

    def test_w_a_star1(self):
        state = PancakesState(state_array=[3, 1, 0, 2], g=0, parent=None, lev=0, n_pancakes=4)
        search = Search()
        path, _ = search.w_a_star(state, w=1)
        path2 = [[3, 2, 1, 0], [3, 2, 0, 1], [3, 1, 0, 2]]
        self.assertEqual(True, path == path2)

        state2 = PancakesState(state_array=[3, 2, 0, 1], g=0, parent=None, lev=0, n_pancakes=4)
        path3, _ = search.w_a_star(state2, w=1)
        path4 = [[3, 2, 1, 0], [3, 2, 0, 1]]
        self.assertEqual(True, path3 == path4)

    def test_w_a_star2(self):
        state = PancakesState(state_array=[3, 1, 0, 2], g=0, parent=None, lev=0, n_pancakes=4)
        search = Search()
        path, _ = search.w_a_star(state, w=2)
        path2 = [[3, 2, 1, 0], [3, 2, 0, 1], [3, 1, 0, 2]]
        self.assertEqual(True, path == path2)

        state2 = PancakesState(state_array=[3, 2, 0, 1], g=0, parent=None, lev=0, n_pancakes=4)
        path3, _ = search.w_a_star(state2, w=2)
        path4 = [[3, 2, 1, 0], [3, 2, 0, 1]]
        self.assertEqual(True, path3 == path4)

    def test_update_weight(self):
        search = Search()
        search.init_weight_data(update_weight=True, ws=[1, 1.1, 1.2], update_interval=1)
        search.update_weight()
        self.assertEqual(True, search.w == 1)

        search.statistics.nodes_generated += 1
        search.update_weight()
        self.assertEqual(True, search.w == 1.1)

        search.statistics.nodes_generated += 1
        search.update_weight()
        self.assertEqual(True, search.w == 1.2)

    def test_w_a_star_increment1(self):
        statistics = Statistics()
        state = PancakesState(state_array=[3, 1, 0, 2], g=0, parent=None, lev=0, n_pancakes=4)
        search = Search(statistics=statistics)
        path, _ = search.w_a_star(state, w=1, update_weight=True, gap_heuristics=True, minus=1)
        path2 = [[3, 2, 1, 0], [3, 2, 0, 1], [3, 1, 0, 2]]
        self.assertEqual(True, path == path2)

        state2 = PancakesState(state_array=[3, 2, 0, 1], g=0, parent=None, lev=0, n_pancakes=4)
        path3, _ = search.w_a_star(state2, w=1, update_weight=True, gap_heuristics=True, minus=1)
        path4 = [[3, 2, 1, 0], [3, 2, 0, 1]]
        self.assertEqual(True, path3 == path4)

    def test_w_a_star_increment2(self):
        statistics = Statistics()
        state = PancakesState(state_array=[3, 1, 0, 2], g=0, parent=None, lev=0, n_pancakes=4)
        search = Search(statistics=statistics)
        path, _ = search.w_a_star(state, w=1, update_weight=True, gap_heuristics=True, minus=1)
        path2 = [[3, 2, 1, 0], [3, 2, 0, 1], [3, 1, 0, 2]]
        self.assertEqual(True, path == path2)

        state2 = PancakesState(state_array=[3, 2, 0, 1], g=0, parent=None, lev=0, n_pancakes=4)
        path3, _ = search.w_a_star(state2, w=1, update_weight=True, gap_heuristics=True, minus=1)
        path4 = [[3, 2, 1, 0], [3, 2, 0, 1]]
        self.assertEqual(True, path3 == path4)

if __name__ == '__main__':
    unittest.main()
