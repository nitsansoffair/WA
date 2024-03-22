from Statistics import Statistics

FOUND = -1
NOT_FOUND = -2
class Search:
    def __init__(self, statistics=None, use_table=False, index=0, ws=None):
        self.init_tables(index=index)
        self.init_stats(statistics=statistics)
        self.init_weight_data(ws=ws, update_weight=True)
        self.use_table = use_table

    def init_tables(self, index):
        self.heuristics = {}
        self.states = {}
        self.expands = {}
        self.index = index

    def init_stats(self, statistics=None):
        if statistics is None:
            self.statistics = Statistics()
        else:
            self.statistics = statistics
        self.statistics.init_stats()

    def string_path(self, path, bound):
        path_string = f""
        for state in path:
            path_string += f"\t{state.state_string()}"
        total_string = f"bound: {bound}, path: {path_string}"
        return total_string

    def ida_star(self, root, w=1, update_weight=False, maximum_weight=256, multiply_weight=1.5, maximum_expands=float('inf')):
        self.init_tables(index=1)
        self.init_stats()
        bound = root.heuristics()
        path = [root]
        while True:
            t, path_result = self.search(path, 0, bound, w=w)
            if t is FOUND:
                return path_result, bound
            if t is float('inf') or self.statistics.nodes_generated > maximum_expands:
                return NOT_FOUND, None
            if update_weight and w < maximum_weight:
                w *= multiply_weight
            bound = t

    def search(self, path, g, bound, w=1, gap_heuristics=False, minus=1):
        state = path[-1]
        heuristics = self.get_heuristics(state=state, gap_heuristics=gap_heuristics, minus=minus)
        f = g + heuristics
        if f > bound:
            self.statistics.inc_prunings()
            return f, path
        if state.is_goal():
            return FOUND, path
        min = float('inf')
        expands, _ = state.expand()
        for succ in expands:
            self.statistics.inc_nodes_generated()
            path_state_array = self.get_state_arrays(path)
            if succ.state_array not in path_state_array:
                path.append(succ)
                t, path_result = self.search(path, g + state.cost_node_succ(), bound, w=w, gap_heuristics=gap_heuristics, minus=minus)
                if t is FOUND:
                    return FOUND, path_result
                if t < min:
                    min = t
                path.pop()
        return min, path

    def get_heuristics(self, state, w=1, gap_heuristics=False, minus=1):
        index, n_index = state.get_index(index=self.index)
        self.index = n_index
        if self.use_table and index in self.heuristics.keys():
            return w * self.heuristics[index]
        else:
            heuristics = state.heuristics(gap_heuristics=gap_heuristics, minus=minus)
            self.save_heuristics(state=state, value=heuristics)
            return w * heuristics

    def save_heuristics(self, state, value=None):
        index, n_index = state.get_index(index=self.index)
        self.index = n_index
        self.heuristics[index] = value

    def get_f_value(self, state, w=1, gap_heuristics=False, minus=1):
        heuristics = self.get_heuristics(state=state, w=w, gap_heuristics=gap_heuristics, minus=minus)
        g = state.cost()
        return g + heuristics

    def init_visited(self):
        self.visited = []

    def bfs_search(self, state):
        q = []
        self.init_visited()
        self.visited.append(state.state_array)
        q.append(state)
        while len(q) > 0:
            v = q.pop(0)
            if v.is_goal():
                return v
            ws, _ = v.expand()
            for w in ws:
                if not w.state_array in self.visited:
                    self.visited.append(w.state_array)
                    q.append(w)

    def get_min(self, open, w=1, gap_heuristics=False, minus=1):
        f_min = float('inf')
        state_min = None
        for state in open:
            f_value = self.get_f_value(state=state, w=w, gap_heuristics=gap_heuristics, minus=minus)
            if f_value < f_min:
                f_min = f_value
                state_min = state
        return state_min

    def get_state_arrays(self, open):
        state_arrays = []
        for state in open:
            state_arrays.append(state.state_array)
        return state_arrays

    def update_weight(self):
        if self.statistics.nodes_generated > 0 and self.statistics.nodes_generated % self.update_interval == 0:
            self.w_index = min(self.w_index + 1, len(self.ws) - 1)
            self.w = self.ws[self.w_index]

    def init_weight_data(self, w=1, update_weight=False, ws=None, update_interval=1000):
        if update_weight:
            if ws is not None:
                self.ws = ws
            else:
                self.ws = [1]
            self.w_index = 0
            self.w = self.ws[self.w_index]
            self.update_interval = update_interval
        else:
            self.w = w

    def save_states(self, state, expands):
        index, n_index = state.get_index(index=self.index)
        self.index = n_index
        self.states[index] = expands

    def get_expands(self, state):
        index, n_index = state.get_index(index=self.index)
        self.index = n_index
        if self.use_table and index in self.states.keys():
            return self.states[index]
        else:
            expands, n_index = state.expand(index=self.index)
            self.index = n_index
            self.save_states(state=state, expands=expands)
            return expands

    def update_value(self, n, curr, g, gap_heuristics=False, minus=1):
        n.parent = curr
        n.g = g
        heuristics = self.get_heuristics(state=curr, w=1, gap_heuristics=gap_heuristics, minus=minus)
        n.h_val = heuristics
        self.save_heuristics(state=n, value=heuristics)

    def w_a_star(self, state, w=1, update_weight=False, gap_heuristics=False, minus=1, update_interval=1000, verbose=False):
        open = [state]
        self.statistics.init_stats()
        self.init_weight_data(update_interval=update_interval, update_weight=update_weight, w=w, ws=self.ws)
        while len(open) > 0:
            if update_weight:
                self.update_weight()
            curr = self.get_min(open, w=self.w, gap_heuristics=gap_heuristics, minus=minus)
            if curr.is_goal():
                return curr.get_path(), self.w
            curr_index = self.get_state_arrays(open).index(curr.state_array)
            open.pop(curr_index)
            expands = self.get_expands(state=curr)
            for n in expands:
                children = curr.get_path()
                if n.state_array in children:
                    continue
                if self.statistics is not None:
                    self.statistics.inc_nodes_generated(verbose=verbose)
                g = curr.cost() + curr.cost_node_succ()
                if g < n.cost():
                    self.update_value(n=n, curr=curr, g=g, gap_heuristics=gap_heuristics, minus=minus)
                if n.state_array not in self.get_state_arrays(open):
                    open.append(n)