import csv

IncidenceData = dict[tuple[str, int, int], float]

def load_incidence(file_path: str) -> IncidenceData:
    """
    Load cancer incidence rates from a CSV file.
    """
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
    """
    Return the lower bound of the corresponding age group.
    """
    if age < 50 or age > 100:
        raise ValueError("Age must be between 50 and 100.")
    return min((age // 5) * 5, 95)


def get_incidence_rate(
    incidence: IncidenceData,
    cancer: str,
    age: int,
    stage: int
) -> float:
    """
    Return the incidence rate for a cancer, age and stage.
    """
    age_group = get_age_group(age)
    return incidence[(cancer, age_group, stage)]


def load_mortality(file_path: str) -> dict[int, float]:
    """
    Load age-specific annual mortality probabilities.
    """
    mortality = {}
    with open(file_path, "r", newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            age = int(row["age"])
            probability = float(row["mortality_probability"])
            mortality[age] = probability
    return mortality

def load_stage_shift(file_path: str) -> dict:
    """
    Load stage shift probabilities from a CSV file.
    """
    stage_shift = {}
    with open(file_path, "r", newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            cancer = row["cancer_type"]
            uc_stage = int(row["uc_stage"])
            mced_stage = int(row["mced_stage"])
            probability = float(row["probability"])
            stage_shift[(cancer, uc_stage, mced_stage)] = probability
    return stage_shift


def load_dwell_time(file_path: str, scenario: str = "base") -> dict:
    """
    Load cancer stage dwell times.
    """
    dwell_time = {}
    if scenario not in ["base", "fast"]:
        raise ValueError("Invalid dwell time scenario.")
    with open(file_path, "r", newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            cancer = row["cancer_type"]
            stage = int(row["stage"])
            years = float(row[f"{scenario}_years"])
            dwell_time[(cancer, stage)] = years
    return dwell_time


def load_uc_screening(file_path: str) -> dict:
    """
    Load usual care screening characteristics.
    """
    screening = {}
    with open(file_path, "r", newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            cancer = row["cancer_type"]
            screening[cancer] = {"cost": float(row["screening_cost"]),
                                "frequency": float(row["compliance_frequency"]),
                                "specificity": float(row["specificity"]),
                                "eligible_fraction": float(row["eligible_fraction"])}
    return screening


def load_sensitivity(file_path: str) -> dict:
    """
    Load cancer- and stage-specific MCED sensitivity.
    """
    with open(file_path, newline="") as file:
        return {(row["cancer_type"], stage):float(row[f"stage_{stage}"])
                for row in csv.DictReader(file)
                for stage in range(1, 5)}
        
def load_workup_cost(file_path: str) -> dict:
    with open(file_path, newline='') as file:
        return {row['cancer_type']: float(row['workup_cost']) for row in csv.DictReader(file)}
    

def load_survival(file_path: str) -> dict:
    """Load mean post-diagnosis survival."""

    with open(file_path, newline="") as file:
        return {
            (
                row["cancer_type"],
                int(row["age_min"]),
                int(row["stage"])
            ): float(row["mean_survival"])
            for row in csv.DictReader(file)
        }


def load_survival(file_path: str) -> dict:
    """
    Load mean post-diagnosis survival.
    """
    with open(file_path, newline="") as file:
        return {(row["cancer_type"],
                int(row["age_min"]),
                int(row["stage"])): float(row["mean_survival"])
                for row in csv.DictReader(file)}
        

def load_treatment_cost(file_path: str) -> dict:
    """
    Load annual cancer treatment costs.
    """
    with open(file_path, newline="") as file:
        return {(row["cancer_type"], int(row["stage"])): [
                float(row[f"year_{year}"])
                for year in range(1, 6)]
                for row in csv.DictReader(file)}
        
        
def load_baseline_utility(file_path: str) -> dict:
    """
    Load age-specific general population utility.
    """
    utility = {}
    with open(file_path, newline="") as file:
        for row in csv.DictReader(file):
            age_min = int(row["age_min"])
            age_max = int(row["age_max"])
            value = float(row["utility"])
            for age in range(age_min, age_max + 1):
                utility[age] = value
    return utility

def load_cancer_utility(file_path: str) -> dict:
    """
    Load cancer- and stage-specific utility multipliers.
    """
    with open(file_path, newline="") as file:
        return {
            (row["cancer_type"], stage):
                float(row[f"stage_{stage}"])
            for row in csv.DictReader(file)
            for stage in range(1, 5)
        }