import csv

IncidenceData = dict[tuple[str, int, int], float]

def load_incidence(file_path: str) -> IncidenceData:
    """Load cancer incidence rates from a CSV file."""

    incidence = {}

    with open(file_path, "r", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            cancer = row["cancer_type"]
            age = int(row["age_min"])
            stage = int(row["stage"])
            rate = float(row["incidence_rate"])

            incidence[(cancer, age, stage)] = rate

    return incidence

def get_age_group(age: int) -> int:
    """Return the lower bound of the corresponding age group."""

    if age < 50 or age > 100:
        raise ValueError("Age must be between 50 and 100.")

    return min((age // 5) * 5, 95)


def get_incidence_rate(
    incidence: IncidenceData,
    cancer: str,
    age: int,
    stage: int
) -> float:
    """Return the incidence rate for a cancer, age and stage."""

    age_group = get_age_group(age)

    return incidence[(cancer, age_group, stage)]

def load_mortality(file_path: str) -> dict[int, float]:
    """Load age-specific annual mortality probabilities."""

    mortality = {}

    with open(file_path, "r", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            age = int(row["age"])
            probability = float(row["mortality_probability"])

            mortality[age] = probability

    return mortality