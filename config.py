# Simulation settings
cohort_size = 100000
start_age = 50
max_age = 100
cycle_length = 1 # year

# Screening settings
MCED_end_age = 79
UC_end_age = 85
MCED_test_cost = 949
MCED_adherence = 0.90

# MCED test performance
MCED_specificity = 0.995
CSO_accuracy = 0.887 # incorrect cancer signal origin

# Economic settings
cost_discount_rate = 0.03
health_discount_rate = 0.03
treatment_duration = 5

# False-positive outcomes
FP_disutility = 0.05
FP_disutility_duration = 0.5

# Overdiagnosis
undiagnosed_cancer_at_death = 0.05

# Cancer stages
stages = [1, 2, 3, 4]