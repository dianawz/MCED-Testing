from load_data import get_incidence_rate

def calculate_diagnoses(
    population: float,
    incidence_rate: float
) -> float:
    """Calculate the expected number of cancer diagnoses."""

    return population * incidence_rate / 100000

def calculate_deaths(
    population: float,
    mortality_probability: float
) -> float:
    """Calculate the expected number of deaths."""

    return population * mortality_probability


def update_population(
    population: float,
    diagnoses: float,
    deaths: float
) -> float:
    """Update the undiagnosed population."""

    return population - diagnoses - deaths


def simulate_usual_care(
    incidence: dict,
    mortality: dict,
    cancer: str,
    cohort_size: int = 100000,
    start_age: int = 50,
    max_age: int = 100
) -> list[dict]:
    """Simulate annual cancer diagnoses and background deaths."""

    population = float(cohort_size)
    results = []

    for age in range(start_age, max_age):

        stage_cases = []

        # Calculate diagnoses for each stage
        for stage in range(1, 5):

            rate = get_incidence_rate(
                incidence, cancer, age, stage
            )

            cases = calculate_diagnoses(population, rate)

            stage_cases.append(cases)

        total_cases = sum(stage_cases)

        # Calculate background deaths
        deaths = calculate_deaths(
            population, mortality[age]
        )

        # Update population
        remaining = update_population(
            population, total_cases, deaths
        )

        # Record annual results
        results.append({
            "age": age,
            "population": population,
            "stage_1": stage_cases[0],
            "stage_2": stage_cases[1],
            "stage_3": stage_cases[2],
            "stage_4": stage_cases[3],
            "total_cases": total_cases,
            "deaths": deaths,
            "remaining": remaining
        })

        population = remaining

    return results