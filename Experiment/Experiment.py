import random
from copy import deepcopy
from random import shuffle

import numpy as np
import matplotlib.pyplot as plt

from States import states_15puzzle_large
from State.PuzzleState import PuzzleState
from Statistics import Statistics
from State.PancakesState import PancakesState

FOUND = -1
NOT_FOUND = -2
class Experiment:
    def __init__(self):
        self.results_file = f"../results"
        self.statistics = Statistics()

    def get_expanded_state(self, state, expands):
        path = []
        for i in range(int(expands)):
            path += [state.state_array]
            states, _ = state.expand()
            n_expands = len(states)
            while state.state_array in path:
                state = states[random.randint(a=0, b=n_expands - 1)]
        return state

    def generate_states(self, type='pancakes', a_size=7, n_states=3, expands_a=None, hard_coded=False, offset=0):
        states = []
        for i in range(n_states):
            if type == 'pancakes':
                state_array = np.arange(a_size)
                if expands_a is None:
                    shuffle(state_array)
                state_array = list(state_array)
                state = PancakesState(state_array=state_array, g=0, parent=None, lev=0, n_pancakes=a_size)
                if expands_a is not None:
                    state = self.get_expanded_state(state=state, expands=expands_a[i])
            else:
                state_array = np.arange(1, a_size + 1)
                if expands_a is None:
                    shuffle(state_array)
                state_array = list(state_array)
                if hard_coded:
                    state_array = states_15puzzle_large[i + offset]
                state = PuzzleState(state_array=state_array, g=0, parent=None, lev=0)
                if expands_a is not None:
                    state = self.get_expanded_state(state=state, expands=expands_a[i])
                state.parent, state.lev, state.g, state.index = None, 0, 0, i
            states.append(deepcopy(state))
        return states

    def get_path_string(self, state, w, path, update_weight=False):
        return f"update weight: {update_weight}, w: {w}, expanded: {self.statistics.nodes_generated}, length: {len(path)}, " \
               f"start: {state.state_array}, path: {path}"

    def get_summary_string(self, type, a_size, n_simulations, mean_lens, mean_expands, mean_last_ws, var_last_ws, lens,
                           states,
                           update_weight=False, total_weights=1):
        return f"update weight: {update_weight}, type: {type}, total a size: {a_size}, total simulations: {n_simulations}, " \
               f"lens (mean): {mean_lens}, " \
               f"expanded (mean): {mean_expands}, mean last ws: {mean_last_ws}, var last ws: {var_last_ws}, " \
               f"success ratio: {len(lens) / (len(states) * total_weights)}"

    def w_a_star(self, type, states, search, ws, a_size=7, update_weight=False, gap_heuristics=True, minus=1,
                 verbose=False,
                 update_weight_statistics=False, update_interval=1000, verbose_w_a_star=False):
        mean_lens, mean_expands, mean_last_ws, var_lens, var_expands, var_last_ws = [], [], [], [], [], []
        lens, expands, last_ws = [], [], []
        verbose_string = f""
        w_index = 0
        for w in ws:
            for i in range(len(states)):
                state = states[i]
                path, last_w = search.w_a_star(state=state, update_weight=update_weight, gap_heuristics=gap_heuristics,
                                               minus=minus,
                                               update_interval=update_interval, verbose=verbose_w_a_star, w=w)
                if path is None:
                    continue
                lens.append(deepcopy(len(path)))
                expands.append(deepcopy(self.statistics.nodes_generated))
                last_ws.append(last_w)
                if verbose:
                    verbose_string += f"{w_index}.{i}. {self.get_path_string(state, w, path, update_weight)}\n"
                    print(self.get_path_string(state, w, path, update_weight))
            mean_lens.append(np.mean(lens))
            mean_expands.append(np.mean(expands))
            mean_last_ws.append(np.mean(last_ws))
            var_lens.append(np.std(lens))
            var_expands.append(np.std(expands))
            var_last_ws.append(np.std(last_ws))
            w_index += 1
        if verbose:
            verbose_string += self.get_summary_string(type=type, a_size=a_size, n_simulations=len(states),
                                                      mean_lens=mean_lens,
                                                      mean_expands=mean_expands, mean_last_ws=mean_last_ws,
                                                      var_last_ws=var_last_ws,
                                                      lens=lens, states=states, update_weight=update_weight,
                                                      total_weights=len(ws))
            verbose_string = f"{verbose_string}\n"
            print(self.get_summary_string(type=type, a_size=a_size, n_simulations=len(states), mean_lens=mean_lens,
                                          mean_expands=mean_expands, mean_last_ws=mean_last_ws, var_last_ws=var_last_ws,
                                          lens=lens, states=states, update_weight=update_weight, total_weights=len(ws)))
        if update_weight_statistics:
            mean_expands, mean_lens = expands, lens
        values_y, values_x = deepcopy(mean_lens), deepcopy(mean_expands)
        return np.mean(mean_expands), np.mean(mean_lens), round(np.mean(mean_last_ws), 3), np.mean(var_expands), \
               np.mean(var_lens), round(np.mean(var_last_ws), 3), values_y, values_x, verbose_string

    def get_area(self, values_x, values_y):
        area = 0
        for i in range(len(values_x)):
            area += (values_x[i] * values_y[i]) / 2
        return area

    def calculate_area_ratio(self, values_x, values_y, u_x, u_y):
        return self.get_area(u_x, u_y) / self.get_area(values_x, values_y)

    def get_min_index(self, values, index):
        min_index = index
        for i in range(index, len(values)):
            if values[i][0] < values[min_index][0]:
                min_index = i
        return min_index

    def sort_pairs(self, values):
        u_x, u_y = [], []
        for i in range(len(values)):
            index_min = self.get_min_index(values, i)
            u_x, u_y = u_x + [values[index_min][0]], u_y + [values[index_min][1]]
            values[index_min][0], values[i][0] = values[i][0], values[index_min][0]
            values[index_min][1], values[i][1] = values[i][1], values[index_min][1]
        return u_x, u_y

    def map_to_pairs(self, u_x, u_y):
        values = []
        for i in range(len(u_x)):
            values.append([u_x[i], u_y[i]])
        return values

    def sort_by_x(self, u_x, u_y):
        values = self.map_to_pairs(u_x, u_y)
        return self.sort_pairs(values=values)

    def plot(self, values_x, values_y, label, values_x_u, values_y_u, label_u, values_y_u_2, values_x_u_2, label_u_2,
             values_y_u_3, values_x_u_3, label_u_3, values_x_u_f, values_y_u_f, label_u_f,
             values_y_u_f_2, values_x_u_f_2, label_u_f_2, values_y_u_f_3, values_x_u_f_3, label_u_f_3,
             mean_last_ws_u, mean_last_ws_u_2, mean_last_ws_u_3, mean_last_ws_u_f, mean_last_ws_u_f_2,
             mean_last_ws_u_f_3,
             ws, x_label, y_label, title, path, save=False, plot_u=False):
        fig = plt.figure()
        ax = fig.add_subplot()
        ax.plot(values_x, values_y, color='g')
        u_x = [values_x_u[0], values_x_u_2[0], values_x_u_3[0], values_x_u_f[0], values_x_u_f_2[0], values_x_u_f_3[0]]
        u_y = [values_y_u[0], values_y_u_2[0], values_y_u_3[0], values_y_u_f[0], values_y_u_f_2[0], values_y_u_f_3[0]]
        u_x, u_y = self.sort_by_x(u_x, u_y)
        if plot_u:
            ax.plot(u_x, u_y, color='b')
        ax.scatter(values_x, values_y, color='r', label=label)
        ax.scatter(values_x_u, values_y_u, color='gray', label=label_u)
        ax.annotate(mean_last_ws_u, (values_x_u[0], values_y_u[0]))
        ax.scatter(values_x_u_2, values_y_u_2, color='c', label=label_u_2)
        ax.annotate(mean_last_ws_u_2, (values_x_u_2[0], values_y_u_2[0]))
        ax.scatter(values_x_u_3, values_y_u_3, color='m', label=label_u_3)
        ax.annotate(mean_last_ws_u_3, (values_x_u_3[0], values_y_u_3[0]))
        ax.scatter(values_x_u_f, values_y_u_f, color='y', label=label_u_f)
        ax.annotate(mean_last_ws_u_f, (values_x_u_f[0], values_y_u_f[0]))
        ax.scatter(values_x_u_f_2, values_y_u_f_2, color='k', label=label_u_f_2)
        ax.annotate(mean_last_ws_u_f_2, (values_x_u_f_2[0], values_y_u_f_2[0]))
        ax.scatter(values_x_u_f_3, values_y_u_f_3, color='orange', label=label_u_f_3)
        ax.annotate(mean_last_ws_u_f_3, (values_x_u_f_3[0], values_y_u_f_3[0]))
        for i in range(len(ws)):
            ax.annotate(ws[i], (values_x[i], values_y[i]))
        plt.title(title)
        plt.xlabel(x_label)
        plt.ylabel(y_label)
        plt.legend()
        plt.show(block=False)
        plt.savefig(f"/Users/nitsansoffair/PycharmProjects/weighted_a_star/results/weighted_a_star/{title}.png")
        plt.close()
        return self.calculate_area_ratio(values_x, values_y, u_x, u_y)
