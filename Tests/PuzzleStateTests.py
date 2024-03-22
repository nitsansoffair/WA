import unittest
from copy import deepcopy

import numpy as np

from State.PuzzleState import PuzzleState


class PuzzleStateTests(unittest.TestCase):

    def test_get_col(self):
        state_array = list(np.arange(1, 17))
        puzzle_state = PuzzleState(state_array=state_array, g=0, parent=None, lev=0)
        self.assertEqual(True, puzzle_state.get_row(1 - 1) == 0)
        self.assertEqual(True, puzzle_state.get_row(2 - 1) == 0)
        self.assertEqual(True, puzzle_state.get_row(3 - 1) == 0)
        self.assertEqual(True, puzzle_state.get_row(4 - 1) == 0)

        self.assertEqual(True, puzzle_state.get_row(1 + 4 * 1 - 1) == 1)
        self.assertEqual(True, puzzle_state.get_row(2 + 4 * 1 - 1) == 1)
        self.assertEqual(True, puzzle_state.get_row(3 + 4 * 1 - 1) == 1)
        self.assertEqual(True, puzzle_state.get_row(4 + 4 * 1 - 1) == 1)

        self.assertEqual(True, puzzle_state.get_row(1 + 4 * 2 - 1) == 2)
        self.assertEqual(True, puzzle_state.get_row(2 + 4 * 2 - 1) == 2)
        self.assertEqual(True, puzzle_state.get_row(3 + 4 * 2 - 1) == 2)
        self.assertEqual(True, puzzle_state.get_row(4 + 4 * 2 - 1) == 2)

        self.assertEqual(True, puzzle_state.get_row(1 + 4 * 3 - 1) == 3)
        self.assertEqual(True, puzzle_state.get_row(2 + 4 * 3 - 1) == 3)
        self.assertEqual(True, puzzle_state.get_row(3 + 4 * 3 - 1) == 3)
        self.assertEqual(True, puzzle_state.get_row(4 + 4 * 3 - 1) == 3)

    def test_get_row(self):
        state_array = list(np.arange(1, 17))
        puzzle_state = PuzzleState(state_array=state_array, g=0, parent=None, lev=0)
        self.assertEqual(True, puzzle_state.get_col(1 - 1) == 0)
        self.assertEqual(True, puzzle_state.get_col(2 - 1) == 1)
        self.assertEqual(True, puzzle_state.get_col(3 - 1) == 2)
        self.assertEqual(True, puzzle_state.get_col(4 - 1) == 3)

        self.assertEqual(True, puzzle_state.get_col(1 + 4 * 1 - 1) == 0)
        self.assertEqual(True, puzzle_state.get_col(2 + 4 * 1 - 1) == 1)
        self.assertEqual(True, puzzle_state.get_col(3 + 4 * 1 - 1) == 2)
        self.assertEqual(True, puzzle_state.get_col(4 + 4 * 1 - 1) == 3)

        self.assertEqual(True, puzzle_state.get_col(1 + 4 * 2 - 1) == 0)
        self.assertEqual(True, puzzle_state.get_col(2 + 4 * 2 - 1) == 1)
        self.assertEqual(True, puzzle_state.get_col(3 + 4 * 2 - 1) == 2)
        self.assertEqual(True, puzzle_state.get_col(4 + 4 * 2 - 1) == 3)

        self.assertEqual(True, puzzle_state.get_col(1 + 4 * 3 - 1) == 0)
        self.assertEqual(True, puzzle_state.get_col(2 + 4 * 3 - 1) == 1)
        self.assertEqual(True, puzzle_state.get_col(3 + 4 * 3 - 1) == 2)
        self.assertEqual(True, puzzle_state.get_col(4 + 4 * 3 - 1) == 3)

    def test_get_neighbor(self):
        state_array = list(np.arange(1, 17))
        puzzle_state = PuzzleState(state_array=state_array, g=0, parent=None, lev=0)
        self.assertEqual(True, puzzle_state.get_neighbor(0, type='left') == None)
        self.assertEqual(True, puzzle_state.get_neighbor(0, type='right') == 1)
        self.assertEqual(True, puzzle_state.get_neighbor(0, type='top') == None)
        self.assertEqual(True, puzzle_state.get_neighbor(0, type='bottom') == 4)

        self.assertEqual(True, puzzle_state.get_neighbor(1, type='left') == 0)
        self.assertEqual(True, puzzle_state.get_neighbor(1, type='right') == 2)
        self.assertEqual(True, puzzle_state.get_neighbor(1, type='top') == None)
        self.assertEqual(True, puzzle_state.get_neighbor(1, type='bottom') == 5)

        self.assertEqual(True, puzzle_state.get_neighbor(2, type='left') == 1)
        self.assertEqual(True, puzzle_state.get_neighbor(2, type='right') == 3)
        self.assertEqual(True, puzzle_state.get_neighbor(2, type='top') == None)
        self.assertEqual(True, puzzle_state.get_neighbor(2, type='bottom') == 6)

        self.assertEqual(True, puzzle_state.get_neighbor(3, type='left') == 2)
        self.assertEqual(True, puzzle_state.get_neighbor(3, type='right') == None)
        self.assertEqual(True, puzzle_state.get_neighbor(3, type='top') == None)
        self.assertEqual(True, puzzle_state.get_neighbor(3, type='bottom') == 7)

        self.assertEqual(True, puzzle_state.get_neighbor(4, type='left') == None)
        self.assertEqual(True, puzzle_state.get_neighbor(4, type='right') == 5)
        self.assertEqual(True, puzzle_state.get_neighbor(4, type='top') == 0)
        self.assertEqual(True, puzzle_state.get_neighbor(4, type='bottom') == 8)

        self.assertEqual(True, puzzle_state.get_neighbor(5, type='left') == 4)
        self.assertEqual(True, puzzle_state.get_neighbor(5, type='right') == 6)
        self.assertEqual(True, puzzle_state.get_neighbor(5, type='top') == 1)
        self.assertEqual(True, puzzle_state.get_neighbor(5, type='bottom') == 9)

        self.assertEqual(True, puzzle_state.get_neighbor(6, type='left') == 5)
        self.assertEqual(True, puzzle_state.get_neighbor(6, type='right') == 7)
        self.assertEqual(True, puzzle_state.get_neighbor(6, type='top') == 2)
        self.assertEqual(True, puzzle_state.get_neighbor(6, type='bottom') == 10)

        self.assertEqual(True, puzzle_state.get_neighbor(7, type='left') == 6)
        self.assertEqual(True, puzzle_state.get_neighbor(7, type='right') == None)
        self.assertEqual(True, puzzle_state.get_neighbor(7, type='top') == 3)
        self.assertEqual(True, puzzle_state.get_neighbor(7, type='bottom') == 11)

        self.assertEqual(True, puzzle_state.get_neighbor(8, type='left') == None)
        self.assertEqual(True, puzzle_state.get_neighbor(8, type='right') == 9)
        self.assertEqual(True, puzzle_state.get_neighbor(8, type='top') == 4)
        self.assertEqual(True, puzzle_state.get_neighbor(8, type='bottom') == 12)

        self.assertEqual(True, puzzle_state.get_neighbor(9, type='left') == 8)
        self.assertEqual(True, puzzle_state.get_neighbor(9, type='right') == 10)
        self.assertEqual(True, puzzle_state.get_neighbor(9, type='top') == 5)
        self.assertEqual(True, puzzle_state.get_neighbor(9, type='bottom') == 13)

        self.assertEqual(True, puzzle_state.get_neighbor(10, type='left') == 9)
        self.assertEqual(True, puzzle_state.get_neighbor(10, type='right') == 11)
        self.assertEqual(True, puzzle_state.get_neighbor(10, type='top') == 6)
        self.assertEqual(True, puzzle_state.get_neighbor(10, type='bottom') == 14)

        self.assertEqual(True, puzzle_state.get_neighbor(11, type='left') == 10)
        self.assertEqual(True, puzzle_state.get_neighbor(11, type='right') == None)
        self.assertEqual(True, puzzle_state.get_neighbor(11, type='top') == 7)
        self.assertEqual(True, puzzle_state.get_neighbor(11, type='bottom') == 15)

        self.assertEqual(True, puzzle_state.get_neighbor(12, type='left') == None)
        self.assertEqual(True, puzzle_state.get_neighbor(12, type='right') == 13)
        self.assertEqual(True, puzzle_state.get_neighbor(12, type='top') == 8)
        self.assertEqual(True, puzzle_state.get_neighbor(12, type='bottom') == None)

        self.assertEqual(True, puzzle_state.get_neighbor(13, type='left') == 12)
        self.assertEqual(True, puzzle_state.get_neighbor(13, type='right') == 14)
        self.assertEqual(True, puzzle_state.get_neighbor(13, type='top') == 9)
        self.assertEqual(True, puzzle_state.get_neighbor(13, type='bottom') == None)

        self.assertEqual(True, puzzle_state.get_neighbor(14, type='left') == 13)
        self.assertEqual(True, puzzle_state.get_neighbor(14, type='right') == 15)
        self.assertEqual(True, puzzle_state.get_neighbor(14, type='top') == 10)
        self.assertEqual(True, puzzle_state.get_neighbor(14, type='bottom') == None)

        self.assertEqual(True, puzzle_state.get_neighbor(15, type='left') == 14)
        self.assertEqual(True, puzzle_state.get_neighbor(15, type='right') == None)
        self.assertEqual(True, puzzle_state.get_neighbor(15, type='top') == 11)
        self.assertEqual(True, puzzle_state.get_neighbor(15, type='bottom') == None)

    def test_get_swap_indices(self):
        state_array = list(np.arange(1, 17))
        puzzle_state = PuzzleState(state_array=state_array, g=0, parent=None, lev=0)
        self.assertEqual(True, puzzle_state.get_swap_indices(0) == [1, 4])
        self.assertEqual(True, puzzle_state.get_swap_indices(15) == [14, 11])

    def test_get_states(self):
        state_array = list(np.arange(1, 17))
        puzzle_state = PuzzleState(state_array=state_array, g=0, parent=None, lev=0)
        states, _ = puzzle_state.get_states(0, [0, 3])
        state1 = deepcopy(state_array)
        state1[0], state1[0] = state1[0], state1[0]
        state2 = deepcopy(state_array)
        state2[0], state2[3] = state2[3], state2[0]
        self.assertEqual(True, states[0].state_array == state1)
        self.assertEqual(True, states[1].state_array == state2)

    def test_expand(self):
        state_array = list(np.arange(1, 17))
        puzzle_state = PuzzleState(state_array=state_array, g=0, parent=None, lev=0)
        states, _ = puzzle_state.expand()
        state1 = deepcopy(state_array)
        state1[15], state1[14] = state1[14], state1[15]
        state2 = deepcopy(state_array)
        state2[15], state2[11] = state2[11], state2[15]
        self.assertEqual(True, states[0].state_array == state1)
        self.assertEqual(True, states[1].state_array == state2)
        states2, _ = states[0].expand()
        self.assertEqual(True, len(states2) == 3)
        self.assertEqual(True, states2[0].equal_arrays(states2[0].state_array, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 16, 14, 15]))
        self.assertEqual(True, states2[1].equal_arrays(states2[1].state_array, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16]))
        self.assertEqual(True, states2[2].equal_arrays(states2[2].state_array, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 16, 12, 13, 14, 11, 15]))

    def test_manhattan_distance(self):
        state_array = list(np.arange(1, 17))
        puzzle_state = PuzzleState(state_array=state_array, g=0, parent=None, lev=0)
        self.assertEqual(True, puzzle_state.manhattan_distance(0, 0) == 0)
        self.assertEqual(True, puzzle_state.manhattan_distance(0, 1) == 1)
        self.assertEqual(True, puzzle_state.manhattan_distance(0, 2) == 2)
        self.assertEqual(True, puzzle_state.manhattan_distance(0, 3) == 3)

        self.assertEqual(True, puzzle_state.manhattan_distance(0, 4) == 1)
        self.assertEqual(True, puzzle_state.manhattan_distance(0, 5) == 2)
        self.assertEqual(True, puzzle_state.manhattan_distance(15, 11) == 1)

    def test_heuristics(self):
        state_array = list(np.arange(1, 17))
        puzzle_state = PuzzleState(state_array=state_array, g=0, parent=None, lev=0)
        self.assertEqual(True, puzzle_state.heuristics() == 0)
        states, _ = puzzle_state.expand()
        self.assertEqual(True, states[0].heuristics() == 1)
        self.assertEqual(True, states[1].heuristics() == 1)
        states2, _ = states[0].expand()
        self.assertEqual(True, states2[0].heuristics() == 2)
        self.assertEqual(True, states2[1].heuristics() == 0)
        self.assertEqual(True, states2[2].heuristics() == 2)

    def test_goal(self):
        state_array = list(np.arange(1, 17))
        puzzle_state = PuzzleState(state_array=state_array, g=0, parent=None, lev=0)
        self.assertEqual(True, puzzle_state.is_goal() == True)
        states, _ = puzzle_state.expand()
        self.assertEqual(True, states[0].is_goal() == False)
        self.assertEqual(True, states[1].is_goal() == False)

if __name__ == '__main__':
    unittest.main()
