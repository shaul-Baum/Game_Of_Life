from nature_simulation import SimulationManager
from simulation_visualizer import SimulationVisualizer



file_path = "config.YAML"
screen = [
    ['s', 'h', None, 'p', None, 'r', 'p', None, 'h', 's'],
    [None, 'h', None, 'r', None, 'r', None, None, 'h', None],
    ['r', None, 'p', None, 'h', None, 'h', 'p', None, 'r'],
    ['p', None, 'h', 's', 's', None, 'r', None, 'h', 'p'],
    ['h', None, 'r', 's', 's', 'h', 'h', 'r', None, None],
    [None, 'h', None, 'r', 'h', None, 'r', None, 'p', 'h'],
    ['r', None, 'r', 'p', None, 'p', None, 'h', None, None],
    ['p', 'h', 'r', None, 'h', 'r', None, 'h', 'r', 'p'],
    [None, 'h', None, 'r', 'p', None, 'r', None, 'h', None],
    ['s', 'r', 'p', None, 'h', 'p', None, 'h', None, 's']
]
simulation = SimulationManager(file_path, screen)
population_by_step, events_by_step = simulation.run_simulation()
visualizer = SimulationVisualizer(population_by_step,events_by_step)
visualizer.render()
