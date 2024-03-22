import multiprocessing

import numpy as np

from Experiment import Experiment
from Search.Search import Search


class Multiprocess:
    def __init__(self):
        pass

    def experiment(self, type, n_states, expands_a, a_size, gap_minus, ws, e, update_intervals, use_table=False,
                   verbose_w_a_star=False, plot_u=False, hard_coded=False, offset=0):
        experiment = Experiment()
        file = f"weighted_a_star_s{n_states}_a{a_size}_g{gap_minus}_{type}_e{e}"
        states = experiment.generate_states(type=type, a_size=a_size, n_states=n_states, expands_a=expands_a, hard_coded=hard_coded,
                                            offset=offset)
        search = Search(statistics=experiment.statistics, use_table=use_table, index=n_states, ws=ws)
        expands_weighted_a_star, length_weighted_a_star, mean_last_ws, \
        expands_weighted_a_star_var, length_weighted_a_star_var, var_last_ws, \
        values_y, values_x, verbose_string = \
            experiment.w_a_star(type=type, states=states, search=search, ws=ws, a_size=a_size, update_weight=False, gap_heuristics=True,
                                minus=gap_minus, verbose=True, update_weight_statistics=False, update_interval=None,
                                verbose_w_a_star=verbose_w_a_star)

        expands_weighted_a_star_u_l, length_weighted_a_star_u_l, mean_last_ws_u_l, \
        expands_weighted_a_star_u_l_var, length_weighted_a_star_u_l_var, \
        var_last_ws_u_l, values_y_u_l, values_x_u_l, verbose_string_u_l = \
            experiment.w_a_star(type=type, states=states, search=search, ws=[1], a_size=a_size, update_weight=True, gap_heuristics=True,
                                minus=gap_minus, verbose=True, update_weight_statistics=True, update_interval=update_intervals[0],
                                verbose_w_a_star=verbose_w_a_star)
        expands_weighted_a_star_u_e, length_weighted_a_star_u_e, mean_last_ws_u_e, \
        expands_weighted_a_star_u_e_var, length_weighted_a_star_u_e_var, \
        var_last_ws_u_e, values_y_u_e, values_x_u_e, verbose_string_u_e = \
            experiment.w_a_star(type=type, states=states, search=search, ws=[1], a_size=a_size, update_weight=True, gap_heuristics=True,
                                minus=gap_minus, verbose=True, update_weight_statistics=True, update_interval=update_intervals[1],
                                verbose_w_a_star=verbose_w_a_star)
        expands_weighted_a_star_u_lg, length_weighted_a_star_u_lg, mean_last_ws_u_lg, \
        expands_weighted_a_star_u_lg_var, length_weighted_a_star_u_lg_var, \
        var_last_ws_u_lg, values_y_u_lg, values_x_u_lg, verbose_string_u_lg = \
            experiment.w_a_star(type=type, states=states, search=search, ws=[1], a_size=a_size, update_weight=True, gap_heuristics=True,
                                minus=gap_minus, verbose=True, update_weight_statistics=True, update_interval=update_intervals[2],
                                verbose_w_a_star=verbose_w_a_star)

        expands_weighted_a_star_u_f_l, length_weighted_a_star_u_f_l, mean_last_ws_u_f_l, \
        expands_weighted_a_star_u_f_l_var, length_weighted_a_star_u_f_l_var, \
        var_last_ws_u_f_l, values_y_u_f_l, values_x_u_f_l, verbose_string_u_f_l = \
            experiment.w_a_star(type=type, states=states, search=search, ws=[1], a_size=a_size, update_weight=True, gap_heuristics=True,
                                minus=gap_minus, verbose=True, update_weight_statistics=True, update_interval=update_intervals[3],
                                verbose_w_a_star=verbose_w_a_star)
        expands_weighted_a_star_u_f_e, length_weighted_a_star_u_f_e, mean_last_ws_u_f_e, \
        expands_weighted_a_star_u_f_e_var, length_weighted_a_star_u_f_e_var, \
        var_last_ws_u_f_e, values_y_u_f_e, values_x_u_f_e, verbose_string_u_f_e = \
            experiment.w_a_star(type=type, states=states, search=search, ws=[1], a_size=a_size, update_weight=True,
                                gap_heuristics=True,
                                minus=gap_minus, verbose=True, update_weight_statistics=True, update_interval=update_intervals[4],
                                verbose_w_a_star=verbose_w_a_star)
        expands_weighted_a_star_u_f_lg, length_weighted_a_star_u_f_lg, mean_last_ws_u_f_lg, \
        expands_weighted_a_star_u_f_lg_var, length_weighted_a_star_u_f_lg_var, \
        var_last_ws_u_f_lg, values_y_u_f_lg, values_x_u_f_lg, verbose_string_u_f_lg = \
            experiment.w_a_star(type=type, states=states, search=search, ws=[1], a_size=a_size, update_weight=True,
                                gap_heuristics=True,
                                minus=gap_minus, verbose=True, update_weight_statistics=True, update_interval=update_intervals[5],
                                verbose_w_a_star=verbose_w_a_star)

        area_ratio = experiment.plot(values_y=values_y, values_x=values_x,

                        values_y_u=[np.mean(values_y_u_l)], values_x_u=[np.mean(values_x_u_l)],
                        label_u=f"Interval {update_intervals[0]}",
                                     mean_last_ws_u=mean_last_ws_u_l,
                        values_y_u_2=[np.mean(values_y_u_e)], values_x_u_2=[np.mean(values_x_u_e)],
                        label_u_2=f"Interval {update_intervals[1]}",
                                     mean_last_ws_u_2=mean_last_ws_u_e,
                        values_y_u_3=[np.mean(values_y_u_lg)], values_x_u_3=[np.mean(values_x_u_lg)],
                        label_u_3=f"Interval {update_intervals[2]}",
                                     mean_last_ws_u_3=mean_last_ws_u_lg,
                        values_y_u_f=[np.mean(values_y_u_f_l)], values_x_u_f=[np.mean(values_x_u_f_l)],
                        label_u_f=f"Interval {update_intervals[3]}",
                                     mean_last_ws_u_f=mean_last_ws_u_f_l,
                        values_y_u_f_2=[np.mean(values_y_u_f_e)], values_x_u_f_2=[np.mean(values_x_u_f_e)],
                        label_u_f_2=f"Interval {update_intervals[4]}", values_y_u_f_3=[np.mean(values_y_u_f_lg)],
                                     mean_last_ws_u_f_2=mean_last_ws_u_f_e,
                        values_x_u_f_3=[np.mean(values_x_u_f_lg)], label_u_f_3=f"Interval {update_intervals[5]}",
                                     mean_last_ws_u_f_3=mean_last_ws_u_f_lg,
                        ws=ws, x_label=f"Total expands", y_label=f"Solution length", label=f"Weighted A*",
                        title=f"Iterative Weighted A*", save=True, plot_u=plot_u,
                        path=f"../results/weighted_a_star")

        f = open(f"../results/weighted_a_star/{file}.txt", "a")

        expands_ratio_u_l, lengths_ratio_u_l = round(expands_weighted_a_star_u_l / expands_weighted_a_star, ndigits=2), \
                                               round(length_weighted_a_star_u_l / length_weighted_a_star, ndigits=2)
        expands_ratio_u_e, lengths_ratio_u_e = round(expands_weighted_a_star_u_e / expands_weighted_a_star, ndigits=2), \
                                               round(length_weighted_a_star_u_e / length_weighted_a_star, ndigits=2)
        expands_ratio_u_lg, lengths_ratio_u_lg = round(expands_weighted_a_star_u_lg / expands_weighted_a_star,
                                                       ndigits=2), \
                                                 round(length_weighted_a_star_u_lg / length_weighted_a_star, ndigits=2)

        expands_ratio_f_l, lengths_ratio_f_l = round(expands_weighted_a_star_u_f_l / expands_weighted_a_star,
                                                     ndigits=2), \
                                               round(length_weighted_a_star_u_f_l / length_weighted_a_star, ndigits=2)
        expands_ratio_f_e, lengths_ratio_f_e = round(expands_weighted_a_star_u_f_e / expands_weighted_a_star,
                                                     ndigits=2), \
                                               round(length_weighted_a_star_u_f_e / length_weighted_a_star, ndigits=2)
        expands_ratio_f_lg, lengths_ratio_f_lg = round(expands_weighted_a_star_u_f_lg / expands_weighted_a_star,
                                                       ndigits=2), \
                                                 round(length_weighted_a_star_u_f_lg / length_weighted_a_star,
                                                       ndigits=2)

        ratios = f"a size: {a_size}, states: {n_states}, ws: {ws}, gap: {gap_minus}, update by f: false\n" \
                 f"area ratio: {area_ratio}\n" \
                 f"expands ratio u l: {expands_ratio_u_l}, lengths ratio u l: {lengths_ratio_u_l}\n" \
                 f"expands ratio u e: {expands_ratio_u_e}, lengths ratio u e: {lengths_ratio_u_e}\n" \
                 f"expands ratio u lg: {expands_ratio_u_lg}, lengths ratio u lg: {lengths_ratio_u_lg}\n" \
                 f"expands ratio f l: {expands_ratio_f_l}, lengths ratio f l: {lengths_ratio_f_l}\n" \
                 f"expands ratio f e: {expands_ratio_f_e}, lengths ratio f e: {lengths_ratio_f_e}\n" \
                 f"expands ratio f lg: {expands_ratio_f_lg}, lengths ratio f lg: {lengths_ratio_f_lg}\n\n"
        variances = f"expands variance: {expands_weighted_a_star_var}, " \
                    f"lengths variance of: {length_weighted_a_star_var}\n" \
                    f"expands variance u l: {expands_weighted_a_star_u_l_var}, " \
                    f"lengths variance of u l: {length_weighted_a_star_u_l_var}\n" \
                    f"expands variance u e: {expands_weighted_a_star_u_e_var}, " \
                    f"lengths variance of u e: {length_weighted_a_star_u_e_var}\n" \
                    f"expands variance u lg: {expands_weighted_a_star_u_lg_var}, " \
                    f"lengths variance of u lg: {length_weighted_a_star_u_lg_var}\n" \
                    f"expands variance u f l: {expands_weighted_a_star_u_f_l_var}, " \
                    f"lengths variance of u f l: {length_weighted_a_star_u_f_l_var}\n" \
                    f"expands variance u f e: {expands_weighted_a_star_u_f_e_var}, " \
                    f"lengths variance of u f e: {length_weighted_a_star_u_f_e_var}\n" \
                    f"expands variance u f lg: {expands_weighted_a_star_u_f_lg_var}, " \
                    f"lengths variance of u f lg: {length_weighted_a_star_u_f_lg_var}\n"
        ratios += variances
        ratios += f"\ntrace of w:\n{verbose_string}\n" \
                  f"trace of u l:\n{verbose_string_u_l}\n" \
                  f"trace of u e:\n{verbose_string_u_e}\n" \
                  f"trace of u lg:\n{verbose_string_u_lg}\n" \
                  f"trace of u f l:\n{verbose_string_u_f_l}\n" \
                  f"trace of u f e:\n{verbose_string_u_f_e}\n" \
                  f"trace of u f lg:\n{verbose_string_u_f_lg}"
        print(ratios)

    def experiments(self, type, n_separate_experiments, a_size_a, n_states_a, a_expands_a, gap_minus_a, ws, update_intervals,
                    use_table=False, multiprocess_flag=False, verbose_w_a_star=False, plot_u=False, hard_coded=False, offset=0):
        for e in range(n_separate_experiments):
            for a_size in a_size_a:
                for i in range(len(n_states_a)):
                    for gap_minus in gap_minus_a:
                        p = multiprocessing.Process(target=self.experiment, args=(type, n_states_a[i], a_expands_a[i], a_size,
                                                                                  gap_minus, ws, e, update_intervals, use_table,
                                                                                  verbose_w_a_star, plot_u, hard_coded, offset))
                        p.start()
                        if not multiprocess_flag:
                            p.join()

if __name__ == '__main__':
    n_separate_experiments, gap_minus_a, type = 3, [3], 'puzzle'
    a_size_a, n_states_a, a_expands_a, update_intervals, offset = [16], [5], [[33] * 5], \
                                                          [10, 100, 1000, 10000, 100000, 1000000], 0
    use_table, multiprocess_flag, verbose_w_a_star, plot_u, hard_coded = True, False, False, True, False
    ws = [1, 1.1, 1.2, 1.5, 2, 3, 5, 10, 20, 50]
    multiprocess = Multiprocess()
    multiprocess.experiments(type=type, n_separate_experiments=n_separate_experiments, a_size_a=a_size_a, n_states_a=n_states_a,
                             a_expands_a=a_expands_a, gap_minus_a=gap_minus_a, ws=ws, update_intervals=update_intervals,
                             multiprocess_flag=multiprocess_flag, use_table=use_table, verbose_w_a_star=verbose_w_a_star,
                             plot_u=plot_u, hard_coded=hard_coded, offset=offset)