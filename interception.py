import math

def calculate_slip_rate(dwell: float, screening_interval: float = 1.0) -> float:
    """
    Calculate the probability of missing a screening opportunity.
    """
    if dwell <= 0 or screening_interval <= 0:
        raise ValueError("Dwell time and screening interval must be positive.")
    return 1 - (dwell / screening_interval * (1 - math.exp(-screening_interval / dwell)))


def calculate_interception(
    cancer: str,
    clinical_stage: int,
    sensitivity: dict,
    dwell_time: dict,
    screening_interval: float = 1.0
) -> dict:
    """Calculate MCED interception probabilities by stage."""

    detected = {}

    missed = 0.0
    previous_sensitivity = 0.0

    for stage in range(1, clinical_stage + 1):

        current_sensitivity = sensitivity[(cancer, stage)]

        newly_detectable = (
            current_sensitivity - previous_sensitivity
        )

        available = newly_detectable + missed

        dwell = dwell_time[(cancer, stage)]

        # Half dwell time at the clinical diagnosis stage
        if stage == clinical_stage:
            dwell *= 0.5

        slip = calculate_slip_rate(
            dwell,
            screening_interval
        )

        detected[stage] = available * (1 - slip)

        missed = available * slip

        previous_sensitivity = current_sensitivity

    clinical = 1 - previous_sensitivity + missed

    return {
        "mced": detected,
        "uc": clinical
    }
    
    
def build_same_stage_probabilities(
    sensitivity: dict,
    dwell_time: dict,
    adherence: float = 0.90
) -> dict:
    """Estimate conditional MCED detection probabilities
    among cases without a stage shift."""

    probabilities = {}

    cancers = sorted({
        cancer for cancer, stage in sensitivity
    })

    for cancer in cancers:
        for clinical_stage in range(1, 5):

            result = calculate_interception(
                cancer,
                clinical_stage,
                sensitivity,
                dwell_time
            )

            detected = result["mced"]

            earlier_stage = sum(
                probability
                for stage, probability in detected.items()
                if stage < clinical_stage
            )

            same_stage = detected[clinical_stage]

            unchanged = 1 - adherence * earlier_stage

            probabilities[(cancer, clinical_stage)] = (
                adherence * same_stage / unchanged
                if unchanged > 0 else 0.0
            )

    return probabilities