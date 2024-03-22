import math
from copy import deepcopy

from State.State import State
import numpy as np
class PuzzleState(State):
    def __init__(self, state_array, g, parent, lev, index=None):
        super().__init__()
        self.BLANK = len(state_array)
        self.state_array = state_array
        self.n_rows = math.sqrt(len(state_array))
        self.g = g
        self.parent = parent
        self.lev = lev
        self.goal_state_array = np.arange(1, len(state_array) + 1)
        self.cost_node_successor = 1
        self.f_val = None
        self.h_val = None
        self.index = index

    def get_index(self, index):
        if self.index is None:
            self.index = index
            return self.index, index + 1
        return self.index, index

    def get_neighbor(self, blank_index, type):
        if type == 'left':
            return (self.get_col(blank_index) - 1 + self.get_row(blank_index) * self.n_rows) if blank_index % self.n_rows > 0 else None
        elif type == 'right':
            return (self.get_col(blank_index) + 1 + self.get_row(blank_index) * self.n_rows) if blank_index % self.n_rows < self.n_rows - 1 else None
        elif type == 'top':
            return self.get_col(blank_index) + (self.get_row(blank_index) - 1) * self.n_rows if int(blank_index / self.n_rows) > 0 else None
        elif type == 'bottom':
            return self.get_col(blank_index) + (self.get_row(blank_index) + 1) * self.n_rows if int(blank_index / self.n_rows + 1) < self.n_rows else None

    def get_indices(self, blank_index):
        return [
            self.get_neighbor(blank_index, type='left'),
            self.get_neighbor(blank_index, type='right'),
            self.get_neighbor(blank_index, type='top'),
            self.get_neighbor(blank_index, type='bottom')
        ]

    def get_swap_indices(self, blank_index):
        swap_indices = self.get_indices(blank_index)
        indices = []
        for swap_index in swap_indices:
            if swap_index is not None:
                indices.append(int(swap_index))
        return indices

    def get_states(self, blank_index, swap_indices, index=None):
        states = []
        for swap_index in swap_indices:
            state_array = deepcopy(self.state_array)
            state_array[blank_index], state_array[swap_index] = state_array[swap_index], state_array[blank_index]
            states.append(PuzzleState(state_array=state_array, g=self.g + 1, parent=self, lev=self.lev + 1, index=index))
            if index is not None:
                index += 1
        return states, index

    def expand(self, index=1):
        blank_index = int(self.state_array.index(self.BLANK))
        swap_indices = self.get_swap_indices(blank_index)
        return self.get_states(blank_index, swap_indices, index)

    def cost(self):
        return self.g

    def father(self):
        return self.parent

    def level(self):
        return self.lev

    def equals(self, state):
        return self.equal_arrays(self.state_array, state.state_array)

    def equal_arrays(self, state_array1, state_array2):
        if len(state_array1) != len(state_array2):
            raise ValueError('arrays length should be equal')
        for i in range(len(state_array1)):
            if state_array1[i] != state_array2[i]:
                return False
        return True

    def is_goal(self):
        return self.equal_arrays(self.state_array, self.goal_state_array)

    def f_value(self, w=1, gap_heuristics=False, minus=False):
        if self.f_val is None:
            f_value = self.cost() + w * self.heuristics()
        else:
            f_value = self.f_val
        return f_value

    def get_path(self):
        path = []
        curr = self
        while curr is not None:
            path += [list(curr.state_array)]
            curr = curr.father()
        return path

    def get_path_string(self):
        path_string = f""
        curr = self
        while curr is not None:
            path_string += f"\t\t{curr.state_string()}"
            curr = curr.father()
        return path_string

    def get_row(self, puzzle):
        return int((puzzle) / self.n_rows)

    def get_col(self, puzzle):
        return int((puzzle) % self.n_rows)

    def row_difference(self, puzzle, index):
        return abs(self.get_row(puzzle) - self.get_row(index))

    def col_difference(self, puzzle, index):
        return abs(self.get_col(puzzle) - self.get_col(index))

    def manhattan_distance(self, puzzle, index):
        return self.row_difference(puzzle, index) + self.col_difference(puzzle, index)

    def heuristics(self, gap_heuristics=False, minus=1):
        if self.h_val is not None:
            value = self.h_val
        else:
            value = 0
            index = 0
            for puzzle in self.state_array:
                if puzzle != self.BLANK:
                    value += self.manhattan_distance(puzzle - 1, index)
                index += 1
        return value

    def goal(self):
        return self.goal_state_array

    def cost_node_succ(self):
        return self.cost_node_successor

    def state_string(self):
        string = f""
        i = 0
        for p in self.state_array:
            if i % self.n_rows == 0:
                string += f"\n"
            if p == self.BLANK:
                p = ""
            string += f"{p}\t"
            i += 1
        return string