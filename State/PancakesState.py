from Search.Search import Search
from State.State import State
import numpy as np
class PancakesState(State):
    def __init__(self, state_array, g, parent, lev, n_pancakes=10, heuristics_state_divide=.8, index=None):
        super().__init__()
        self.n_pancakes = n_pancakes
        self.state_array = state_array
        self.g = g
        self.parent = parent
        self.lev = lev
        self.goal_state_array = np.arange(self.n_pancakes)[::-1]
        self.cost_node_successor = 1
        self.bfs_explored = False
        self.heuristics_value = None
        self.bfs_explored_second_chance = False
        self.f_val = None
        self.h_val = None
        self.heuristics_state = None
        self.heuristics_state_divide = heuristics_state_divide
        self.index = index

    def mark_bfs_explored(self):
        self.bfs_explored = True

    def is_bfs_explored(self):
        return self.bfs_explored

    def mark_bfs_explored_second_chance(self):
        self.bfs_explored_second_chance = True

    def is_bfs_explored_second_chance(self):
        return self.bfs_explored_second_chance

    def get_index(self, index):
        if self.index is None:
            self.index = index
            return self.index, index + 1
        return self.index, index

    def expand(self, index=1):
        list = []
        for i in range(self.n_pancakes):
            state, index = self.flip(i, index)
            list.append(state)
        return list, index

    def flip(self, i, index=None):
        prefix = self.state_array[:i]
        postfix = self.state_array[i:]
        flipped = list(prefix) + list(postfix[::-1])
        state = PancakesState(flipped, self.cost() + 1, self, self.level() + 1, self.n_pancakes,
                              heuristics_state_divide=self.heuristics_state_divide, index=index)
        return state, index + 1 if index is not None else None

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

    def f_value(self, second_chance=False, value=None, w=1, gap_heuristics=False, minus=1):
        if self.f_val is None:
            f_value = self.cost() + w * self.heuristics(second_chance=second_chance, value=value, gap_heuristics=gap_heuristics,
                                                        minus=minus)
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
            path_string = f"{path_string}\t{curr.state_string()}"
            curr = curr.father()
        return path_string

    def get_heuristics_state_array(self):
        if self.heuristics_state is not None:
            return self.heuristics_state.state_array
        self.init_heuristics_state()
        return self.heuristics_state.state_array

    def init_heuristics_state(self):
        heuristic_search_n_pancakes = int(self.n_pancakes * self.heuristics_state_divide)
        heuristic_search_array = []
        for i in self.state_array:
            if i < heuristic_search_n_pancakes:
                heuristic_search_array.append(i)
        heuristic_search_state = PancakesState(state_array=heuristic_search_array, g=0, parent=None, lev=0,
                                               n_pancakes=heuristic_search_n_pancakes)
        self.heuristics_state = heuristic_search_state

    def get_gap_heuristics(self, minus):
        gap = 0
        for i in range(len(self.state_array) - 1):
            if self.state_array[i] != self.state_array[i + 1] + 1:
                gap += 1
        total_gap = max(gap - minus, 0)
        return total_gap

    def heuristics(self, second_chance=False, value=None, gap_heuristics=False, minus=1):
        if self.h_val is not None:
            return self.h_val
        if gap_heuristics:
            return self.get_gap_heuristics(minus=minus)
        if self.heuristics_state is None:
            self.init_heuristics_state()
        search = Search()
        goal = search.bfs_search(state=self.heuristics_state)
        if goal is None:
            goal = search.bfs_search(state=self.heuristics_state)
        self.heuristics_value = goal.level()
        return self.heuristics_value

    def goal(self):
        return self.goal_state_array

    def cost_node_succ(self):
        return self.cost_node_successor

    def state_string(self):
        string = f""
        for p in self.state_array:
            string += f"{p} "
        return string