import sys
print(sys.executable)

import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl

traffic = ctrl.Antecedent(np.arange(0, 101, 1), 'traffic')
wait = ctrl.Antecedent(np.arange(0, 121, 1), 'wait')
green = ctrl.Consequent(np.arange(10, 91, 1), 'green')

traffic['low'] = fuzz.trimf(traffic.universe, [0, 0, 40])
traffic['medium'] = fuzz.trimf(traffic.universe, [20, 50, 80])
traffic['high'] = fuzz.trimf(traffic.universe, [60, 100, 100])

wait['short'] = fuzz.trimf(wait.universe, [0, 0, 40])
wait['medium'] = fuzz.trimf(wait.universe, [20, 60, 100])
wait['long'] = fuzz.trimf(wait.universe, [80, 120, 120])

green['short'] = fuzz.trimf(green.universe, [10, 20, 40])
green['medium'] = fuzz.trimf(green.universe, [30, 50, 70])
green['long'] = fuzz.trimf(green.universe, [60, 90, 90])

rule1 = ctrl.Rule(traffic['low'] & wait['short'], green['short'])
rule2 = ctrl.Rule(traffic['medium'] & wait['medium'], green['medium'])
rule3 = ctrl.Rule(traffic['high'] & wait['long'], green['long'])

system = ctrl.ControlSystem([rule1, rule2, rule3])
simulation = ctrl.ControlSystemSimulation(system)

simulation.input['traffic'] = 80
simulation.input['wait'] = 100

simulation.compute()

print("Recommended Green Time:", simulation.output['green'])