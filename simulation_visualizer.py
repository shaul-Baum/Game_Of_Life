# import matplotlib.pyplot as plt
import plotly.graph_objects as go

class SimulationVisualizer:

    def __init__(self,population_by_step,events_by_step):
        self.population_by_step = population_by_step
        self.events_by_step = events_by_step

    def get_population_series(self):
        steps = sorted(self.population_by_step.keys())

        p, h, r = [], [], []

        for step in steps:
            counts = self.population_by_step[step]
            p.append(counts.get("p", 0))
            h.append(counts.get("h", 0))
            r.append(counts.get("r", 0))

        return steps, p, h, r

    def plot_population_over_time(self,steps,p,h,r):
        fig = go.Figure()

        fig.add_trace(go.Scatter(x=steps, y=p, mode='lines+markers', name='Predators'))
        fig.add_trace(go.Scatter(x=steps, y=h, mode='lines+markers', name='Herbivores'))
        fig.add_trace(go.Scatter(x=steps, y=r, mode='lines+markers', name='Resources'))

        fig.show()

    def render(self):
        steps,p,h,r = self.get_population_series()
        self.plot_population_over_time(steps,p,h,r)