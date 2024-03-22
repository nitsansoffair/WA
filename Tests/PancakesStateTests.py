import unittest

from State.PancakesState import PancakesState


class PancakesStateTest(unittest.TestCase):
    def test_expand(self):
        list = [
            [3, 2, 1, 0],
            [0, 3, 2, 1],
            [0, 1, 3, 2],
            [0, 1, 2, 3]
        ]
        state = PancakesState(state_array=[0, 1, 2, 3], g=0, parent=None, lev=0, n_pancakes=4)
        states, _ = state.expand()
        for i in range(len(list)):
            self.assertEqual(True, state.equal_arrays(list[i], states[i].state_array))

    def test_flip(self):
        state = PancakesState(state_array=[0, 1, 2, 3], g=0, parent=None, lev=0, n_pancakes=4)
        state2 = [0, 1, 3, 2]
        state3, _ = state.flip(2)
        self.assertEqual(True, state.equal_arrays(state3.state_array, state2))

        state5 = [0, 1, 2, 3]
        state4, _ = state.flip(1)
        self.assertEqual(False, state.equal_arrays(state4.state_array, state5))

    def test_cost(self):
        state = PancakesState(state_array=[0, 1, 2, 3], g=0, parent=None, lev=0, n_pancakes=4)
        self.assertEqual(True, state.cost() == 0)

        state2, _ = state.flip(0)
        self.assertEqual(True, state2.cost() == 1)

    def test_father(self):
        state = PancakesState(state_array=[0, 1, 2, 3], g=0, parent=None, lev=0, n_pancakes=4)
        self.assertEqual(True, state.father() == None)

        state2, _ = state.flip(0)
        self.assertEqual(True, state2.father() == state)

    def test_level(self):
        state = PancakesState(state_array=[0, 1, 2, 3], g=0, parent=None, lev=0, n_pancakes=4)
        self.assertEqual(True, state.level() == 0)

        state2, _ = state.flip(0)
        self.assertEqual(True, state2.level() == 1)

    def test_equals(self):
        state = PancakesState(state_array=[0, 1, 2, 3], g=0, parent=None, lev=0, n_pancakes=4)
        state2 = PancakesState(state_array=[0, 1, 2, 4], g=0, parent=None, lev=0, n_pancakes=4)
        self.assertEqual(True, not state.equals(state2))

        state3 = PancakesState(state_array=[0, 1, 2, 3], g=0, parent=None, lev=0, n_pancakes=4)
        self.assertEqual(True, state.equals(state3))

    def test_equal_arrays(self):
        state = PancakesState(state_array=[0, 1, 2, 3], g=0, parent=None, lev=0, n_pancakes=4)
        list1 = [1, 2, 3]
        list2 = [1, 2, 3]
        self.assertEqual(True, state.equal_arrays(list1, list2))

        list3 = [1, 2, 3]
        list4 = [1, 2, 4]
        self.assertEqual(True, not state.equal_arrays(list3, list4))

    def test_equal_arrays2(self):
        state = PancakesState(state_array=[0, 1, 2, 3], g=0, parent=None, lev=0, n_pancakes=4)
        list3 = [1, 2, 3]
        list4 = [1, 2]
        try:
            state.equal_arrays(list3, list4)
        except ValueError as e:
            self.assertEqual(True, str(e) == 'arrays length should be equal')
            self.assertEqual(True, type(e) == ValueError)

    def test_heuristics(self):
        state = PancakesState(state_array=[3, 2, 1, 0], g=0, parent=None, lev=0, n_pancakes=4)
        self.assertEqual(True, state.heuristics(gap_heuristics=True, minus=0) == 0)

        state = PancakesState(state_array=[3, 2, 0, 1], g=0, parent=None, lev=0, n_pancakes=4)
        self.assertEqual(True, state.heuristics(gap_heuristics=True, minus=0) == 2)

        state = PancakesState(state_array=[3, 0, 2, 1], g=0, parent=None, lev=0, n_pancakes=4)
        self.assertEqual(True, state.heuristics(gap_heuristics=True, minus=0) == 2)

    def test_f_value(self):
        state = PancakesState(state_array=[3, 2, 1, 0], g=0, parent=None, lev=0, n_pancakes=4)
        states, _ = state.expand()
        state2 = states[0]
        self.assertEqual(True, state2.f_value(gap_heuristics=True, minus=0) == 4)
        self.assertEqual(True, state.f_value(gap_heuristics=True, minus=0) == 0)

    def test_get_path(self):
        state = PancakesState(state_array=[3, 2, 1, 0], g=0, parent=None, lev=0, n_pancakes=4)
        path = state.get_path()
        states, _ = state.expand()
        state2 = states[0]
        states2, _ = state2.expand()
        state3 = states2[0]
        path2 = state3.get_path()
        self.assertEqual(True, path == [state.state_array])
        self.assertEqual(True, path2 == [state.state_array, state2.state_array, state3.state_array])

    def test_goal(self):
        state = PancakesState(state_array=[0, 1, 2, 3], g=0, parent=None, lev=0, n_pancakes=4)
        goal_state = [3, 2, 1, 0]
        self.assertEqual(True, state.equal_arrays(state.goal(), goal_state))

        goal_state2 = [3, 2, 0, 1]
        self.assertEqual(True, not state.equal_arrays(state.goal(), goal_state2))

    def test_is_goal(self):
        state = PancakesState(state_array=[0, 1, 2, 3], g=0, parent=None, lev=0, n_pancakes=4)
        self.assertEqual(True, not state.is_goal())

        state = PancakesState(state_array=[3, 2, 1, 0], g=0, parent=None, lev=0, n_pancakes=4)
        self.assertEqual(True, state.is_goal())

    def test_cost_node_succ(self):
        state = PancakesState(state_array=[0, 1, 2, 3], g=0, parent=None, lev=0, n_pancakes=4)
        self.assertEqual(True, state.cost_node_successor == 1)
        self.assertEqual(True, not state.cost_node_successor == 0)

    def test_state_string(self):
        state = PancakesState(state_array=[0, 1, 2, 3], g=0, parent=None, lev=0, n_pancakes=4)
        string = "0 1 2 3 "
        self.assertEqual(True, state.state_string() == string)

        string2 = "0 1 3 2 "
        self.assertEqual(True, not state.state_string() == string2)

    def test_is_bfs_explored(self):
        state = PancakesState(state_array=[0, 1, 2, 3], g=0, parent=None, lev=0, n_pancakes=4)
        self.assertEqual(True, state.is_bfs_explored() == False)

    def test_mark_bfs_explored(self):
        state = PancakesState(state_array=[0, 1, 2, 3], g=0, parent=None, lev=0, n_pancakes=4)
        state.mark_bfs_explored()
        self.assertEqual(True, not state.is_bfs_explored() == False)

    def test_is_bfs_explored_second_chance(self):
        state = PancakesState(state_array=[0, 1, 2, 3], g=0, parent=None, lev=0, n_pancakes=4)
        self.assertEqual(True, state.is_bfs_explored_second_chance() == False)

    def test_mark_bfs_explored_second_chance(self):
        state = PancakesState(state_array=[0, 1, 2, 3], g=0, parent=None, lev=0, n_pancakes=4)
        state.mark_bfs_explored_second_chance()
        self.assertEqual(True, not state.is_bfs_explored_second_chance() == False)

    def test_gap_heuristics(self):
        state = PancakesState(state_array=[3, 2, 1, 0], g=0, parent=None, lev=0, n_pancakes=4)
        self.assertEqual(True, state.heuristics(gap_heuristics=True, minus=1) == 0)

        state2 = PancakesState(state_array=[3, 2, 0, 1], g=0, parent=None, lev=0, n_pancakes=4)
        self.assertEqual(True, state2.heuristics(gap_heuristics=True, minus=1) == 1)

        state3 = PancakesState(state_array=[2, 1, 0, 3], g=0, parent=None, lev=0, n_pancakes=4)
        self.assertEqual(True, state3.heuristics(gap_heuristics=True, minus=1) == 0)

if __name__ == '__main__':
    unittest.main()