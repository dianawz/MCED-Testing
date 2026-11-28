from load_data import load_incidence, load_mortality
from usual_care import simulate_usual_care


def main() -> None:

    incidence = load_incidence("data/incidence.csv")
    mortality = load_mortality("data/mortality.csv")

    results = simulate_usual_care(
        incidence,
        mortality,
        cancer="lung"
    )

    for row in results[:5]:
        print(row)


if __name__ == "__main__":
    main()