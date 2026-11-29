from load_data import get_incidence_rate

def calculate_diagnoses(
    population: float,
    incidence_rate: float
) -> float:
    """
    Calculate the expected number of cancer diagnoses.
    """
    return population * incidence_rate / 100000

def calculate_deaths(
    population: float,
    mortality_probability: float
) -> float:
    """
    Calculate the expected number of deaths.
    """
    return population * mortality_probability


def update_population(
    population: float,
    diagnoses: float,
    deaths: float
) -> float:
    """
    Update the undiagnosed population.
    """
    return population - diagnoses - deaths


def simulate_usual_care(
    incidence: dict,
    mortality: dict,
    cohort_size: int = 100_000,
    start_age: int = 50,
    max_age: int = 100
) -> list[dict]:
    """
    Simulate annual diagnoses across all cancer types.
    """
    population = float(cohort_size)
    results = []
    cancers = sorted({key[0] for key in incidence})

    for age in range(start_age, max_age):
        diagnoses = {}
        # Calculate diagnoses for all cancers and stages
        for cancer in cancers:
            for stage in range(1, 5):
                rate = get_incidence_rate(incidence, cancer, age, stage)
                cases = calculate_diagnoses(population, rate)
                diagnoses[(cancer, stage)] = cases
        total_cases = sum(diagnoses.values())

        # Calculate background deaths
        deaths = calculate_deaths(population, mortality[age])

        # Update population
        remaining = update_population(population, total_cases, deaths)

        # Record annual results
        results.append({
            "age": age,
            "population": population,
            "diagnoses": diagnoses,
            "total_cases": total_cases,
            "deaths": deaths,
            "remaining": remaining
        })
        population = remaining
    return results


def summarize_diagnoses(results: list[dict]) -> dict:
    """
    Summarize lifetime diagnoses by cancer stage.
    """
    stage_totals = {1: 0.0,
                    2: 0.0,
                    3: 0.0,
                    4: 0.0}
    for row in results:
        for (cancer, stage), cases in row["diagnoses"].items():
            stage_totals[stage] += cases
    return stage_totals