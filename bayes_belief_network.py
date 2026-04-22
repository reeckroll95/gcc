from pgmpy.models import DiscreteBayesianNetwork
from pgmpy.factors.discrete import TabularCPD

# Define the model structure
model = DiscreteBayesianNetwork([
    ('Weather', 'Traffic'),
    ('Traffic', 'Late_to_Work')
])

# Define CPDs
# Weather (0: Sunny, 1: Rainy)
cpd_weather = TabularCPD(
    variable='Weather',
    variable_card=2,
    values=[[0.7],  # Sunny
            [0.3]]  # Rainy
)

# Traffic depends on Weather
cpd_traffic = TabularCPD(
    variable='Traffic',
    variable_card=2,
    values=[
        [0.9, 0.6],  # Light Traffic
        [0.1, 0.4]   # Heavy Traffic
    ],
    evidence=['Weather'],
    evidence_card=[2]
)

# Late_to_Work depends on Traffic
cpd_late = TabularCPD(
    variable='Late_to_Work',
    variable_card=2,
    values=[
        [0.9, 0.6],  # Not Late
        [0.1, 0.4]   # Late
    ],
    evidence=['Traffic'],
    evidence_card=[2]
)

# Add CPDs to the model
model.add_cpds(cpd_weather, cpd_traffic, cpd_late)

# Check model correctness
assert model.check_model(), "Model is incorrect!"

# Print CPDs
for cpd in model.get_cpds():
    print(f"\nCPD of {cpd.variable}:")
    print(cpd)