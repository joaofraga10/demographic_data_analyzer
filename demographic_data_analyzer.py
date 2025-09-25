import os
import io
import pandas as pd

DATA_FILE = "adult.data.csv"

COLUMNS = [
    "age",
    "workclass",
    "fnlwgt",
    "education",
    "education-num",
    "marital-status",
    "occupation",
    "relationship",
    "race",
    "sex",
    "capital-gain",
    "capital-loss",
    "hours-per-week",
    "native-country",
    "salary",
]

DATA_URLS = [
    "https://archive.ics.uci.edu/ml/machine-learning-databases/adult/adult.data",
    "https://raw.githubusercontent.com/ageron/handson-ml2/master/datasets/adult/adult.data",
]

def _ensure_dataset(path=DATA_FILE):
    """Download the dataset if it's not present locally."""
    if os.path.exists(path):
        return path
    try:
        import requests  # type: ignore
    except Exception:
        # requests not available; user must place file manually
        return path
    for url in DATA_URLS:
        try:
            r = requests.get(url, timeout=20)
            r.raise_for_status()
            # Some mirrors don't include header; we just save raw and use names=COLUMNS
            with open(path, "wb") as f:
                f.write(r.content)
            return path
        except Exception:
            continue
    return path  # if all downloads fail, function will later raise on read

def _load_dataframe():
    _ensure_dataset(DATA_FILE)
    if not os.path.exists(DATA_FILE):
        raise FileNotFoundError(
            f\"Dataset '{DATA_FILE}' não encontrado. Coloca o ficheiro na pasta do projeto ou corre com acesso à internet para descarregar automaticamente.\"
        )
    # adult.data uses comma+space in alguns campos; use skipinitialspace=True
    df = pd.read_csv(
        DATA_FILE,
        header=None,
        names=COLUMNS,
        na_values="?",
        skipinitialspace=True,
    )
    # Remove linhas com NaN gerados por '?'
    df = df.dropna()
    return df

def calculate_demographic_data(print_data=True):
    df = _load_dataframe()

    # 1) count por raça (Series)
    race_count = df['race'].value_counts()

    # 2) média de idade dos homens (1 casa decimal)
    average_age_men = round(df.loc[df['sex'] == 'Male', 'age'].mean(), 1)

    # 3) % com Bachelors
    percentage_bachelors = round((df['education'] == 'Bachelors').mean() * 100, 1)

    # 4) % >50K com e sem educação avançada
    advanced = df['education'].isin(['Bachelors', 'Masters', 'Doctorate'])
    higher_education = df[advanced]
    lower_education = df[~advanced]

    higher_education_rich = round((higher_education['salary'] == '>50K').mean() * 100, 1)
    lower_education_rich  = round((lower_education['salary'] == '>50K').mean() * 100, 1)

    # 5) mínimo de horas/semana
    min_work_hours = int(df['hours-per-week'].min())

    # 6) % de ricos entre quem trabalha o mínimo
    min_workers = df[df['hours-per-week'] == min_work_hours]
    rich_percentage = round((min_workers['salary'] == '>50K').mean() * 100, 1)

    # 7) país com maior % >50K
    rich_by_country = df[df['salary'] == '>50K']['native-country'].value_counts()
    totals_by_country = df['native-country'].value_counts()
    pct_by_country = (rich_by_country / totals_by_country * 100).dropna()
    highest_earning_country = pct_by_country.idxmax()
    highest_earning_country_percentage = round(float(pct_by_country.max()), 1)

    # 8) ocupação mais popular >50K na Índia
    india_rich = df[(df['native-country'] == 'India') & (df['salary'] == '>50K')]
    top_IN_occupation = india_rich['occupation'].value_counts().idxmax()

    if print_data:
        print("Number of each race:\n", race_count)
        print("Average age of men:", average_age_men)
        print(f"Percentage with Bachelors degrees: {percentage_bachelors}%")
        print(f"Percentage with higher education that earn >50K: {higher_education_rich}%")
        print(f"Percentage without higher education that earn >50K: {lower_education_rich}%")
        print(f"Min work time: {min_work_hours} hours/week")
        print(f"Percentage of rich among those who work fewest hours: {rich_percentage}%")
        print("Country with highest percentage of rich:", highest_earning_country)
        print("Highest percentage of rich people in country:", highest_earning_country_percentage)
        print("Top occupations in India:", top_IN_occupation)

    return {
        'race_count': race_count,
        'average_age_men': average_age_men,
        'percentage_bachelors': percentage_bachelors,
        'higher_education_rich': higher_education_rich,
        'lower_education_rich': lower_education_rich,
        'min_work_hours': min_work_hours,
        'rich_percentage': rich_percentage,
        'highest_earning_country': highest_earning_country,
        'highest_earning_country_percentage': highest_earning_country_percentage,
        'top_IN_occupation': top_IN_occupation
    }
