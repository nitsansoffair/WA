from datetime import datetime


def decode_int(expands):
    if expands < 999:
        return expands
    elif 999 < expands < 999999:
        return f"{str(expands)[:-3]},{str(expands)[-3:]}"
    elif 999999 < expands < 999999999:
        return f"{str(expands)[:-6]},{str(expands)[-6:-3]},{str(expands)[-3:]}"


class Statistics:
    def __init__(self):
        self.init_stats()

    def init_stats(self):
        self.start_time = datetime.now()
        self.cpu_time = 0
        self.nodes_generated = 0
        self.prunings = 0
        self.table_hits_1 = 0
        self.table_hits_2 = 0
        self.heuristics_values_nstates_1 = {}
        self.heuristics_values_nstates_2 = {}
        self.solution_length = 0
        self.verbose_interval = 10000

    def time_to_seconds(self, time):
        return time.hour * 60 ** 2 + time.minute * 60 + time.second

    def inc_table_hits_2(self):
        self.table_hits_2 += 1

    def inc_table_hits_1(self):
        self.table_hits_1 += 1

    def inc_nodes_generated(self, verbose=False):
        self.nodes_generated += 1
        if verbose and self.nodes_generated % self.verbose_interval == 0:
            now = datetime.now()
            total_time = self.time_to_seconds(now) - self.time_to_seconds(self.start_time)
            print(f"nodes generated: {decode_int(expands=self.nodes_generated)}, "
                  f"time: {decode_int(expands=total_time)}")

    def inc_prunings(self):
        self.prunings += 1

    def save_heuristics_values_1(self, state_array, value):
        if value not in self.heuristics_values_nstates_1.keys():
            self.heuristics_values_nstates_1[value] = [state_array]
        elif state_array not in self.heuristics_values_nstates_1[value]:
            self.heuristics_values_nstates_1[value] += [state_array]

    def save_heuristics_values_2(self, state_array, value):
        if value not in self.heuristics_values_nstates_2.keys():
            self.heuristics_values_nstates_2[value] = [state_array]
        elif state_array not in self.heuristics_values_nstates_2[value]:
            self.heuristics_values_nstates_2[value] += [state_array]

    def get_heuristics_values_1(self):
        values = {}
        for value in self.heuristics_values_nstates_1.keys():
            values[value] = len(self.heuristics_values_nstates_1[value])
        return values

    def get_heuristics_values_2(self):
        values = {}
        for value in self.heuristics_values_nstates_2.keys():
            values[value] = len(self.heuristics_values_nstates_2[value])
        return values

    def heuristics_values_string(self, values):
        string = f""
        for v in values.keys():
            string += f"value: {v}, states: {values[v]}\n"
        return string