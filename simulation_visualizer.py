# import matplotlib.pyplot as plt
import plotly.graph_objects as go

class SimulationVisualizer:

    def __init__(self,population_by_step,events_by_step):
        self.population_by_step = population_by_step
        self.events_by_step = events_by_step
        self.steps = sorted(self.population_by_step.keys())

    def get_population_growth_rate(self):
        gh, gr = [], []

        for step in self.steps:
            step_events = self.events_by_step.get(step, {})
            gh_count = step_events.get("h", {}).get("3", 0)
            gh.append(gh_count)
            gr_count = step_events.get("r", {}).get("3", 0)
            gr.append(gr_count)

        return gh,gr

    def get_population_series(self):
        p, h, r = [], [], []

        for step in self.steps:
            counts = self.population_by_step[step]
            p.append(counts.get("p", 0))
            h.append(counts.get("h", 0))
            r.append(counts.get("r", 0))

        return p, h, r


    def _create_generic_plot(self, data_map, title):
        fig = go.Figure()

        for name, values in data_map.items():
            fig.add_trace(go.Scatter(
                x=self.steps,
                y=values,
                mode='lines+markers',
                name=name
            ))

        fig.update_layout(title=title, xaxis_title="Steps", yaxis_title="Count")
        fig.show()

    def plot_population_over_time(self, p, h, r):
        data = {"Predators": p, "Herbivores": h, "Resources": r}
        self._create_generic_plot(data, "Population Over Time")

    def plot_growth_population_over_time(self, gh, gr):
        data = {"Herbivore Births": gh, "Resource Growth": gr}
        self._create_generic_plot(data, "Population Growth Rate")

    def render(self):
        p,h,r = self.get_population_series()
        self.plot_population_over_time(p,h,r)
        gh,gr = self.get_population_growth_rate()
        self.plot_growth_population_over_time(gh,gr)