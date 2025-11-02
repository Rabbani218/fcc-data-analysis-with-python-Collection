import pandas as pd


def calculate_demographic_data(print_data=True, csv_path="adult-Dataset/adult.data"):
    """Calculate demographic data from the UCI Adult dataset.

    Reads the CSV `adult-Dataset/adult.data` in the repository and computes
    the statistics required by the freeCodeCamp Demographic Data Analyzer
    project. Returns a dictionary with the derived values.
    """
    # Load data
    column_names = [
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

    df = pd.read_csv(csv_path, header=None, names=column_names, na_values="?",
                     skipinitialspace=True)

    # 1. How many people of each race are represented in this dataset?
    race_count = df['race'].value_counts()

    # 2. What is the average age of men?
    average_age_men = round(df[df['sex'] == 'Male']['age'].mean(), 1)

    # 3. What is the percentage of people who have a Bachelor's degree?
    total_count = len(df)
    bachelors_count = len(df[df['education'] == 'Bachelors'])
    percentage_bachelors = round((bachelors_count / total_count) * 100, 1)

    # 4 & 5. Percentage with advanced education (Bachelors, Masters, Doctorate)
    advanced_edu = ['Bachelors', 'Masters', 'Doctorate']
    higher_education = df['education'].isin(advanced_edu)

    higher_education_rich = df[higher_education & (df['salary'] == '>50K')]
    lower_education_rich = df[~higher_education & (df['salary'] == '>50K')]

    if higher_education.sum() > 0:
        higher_education_rich_percent = round((len(higher_education_rich) / higher_education.sum()) * 100, 1)
    else:
        higher_education_rich_percent = 0.0

    if (~higher_education).sum() > 0:
        lower_education_rich_percent = round((len(lower_education_rich) / (~higher_education).sum()) * 100, 1)
    else:
        lower_education_rich_percent = 0.0

    # 6. What is the minimum number of hours a person works per week?
    min_work_hours = int(df['hours-per-week'].min())

    # 7. What percentage of the people who work the minimum number of hours per week have a salary of >50K?
    num_min_workers = df[df['hours-per-week'] == min_work_hours]
    if len(num_min_workers) > 0:
        rich_min_workers = num_min_workers[num_min_workers['salary'] == '>50K']
        rich_percentage = round((len(rich_min_workers) / len(num_min_workers)) * 100, 1)
    else:
        rich_percentage = 0.0

    # 8. What country has the highest percentage of people that earn >50K?
    countries = df['native-country'].value_counts().index.tolist()

    country_percentages = {}
    for country in countries:
        country_df = df[df['native-country'] == country]
        if len(country_df) == 0:
            continue
        num_rich = len(country_df[country_df['salary'] == '>50K'])
        country_percentages[country] = (num_rich / len(country_df)) * 100

    if country_percentages:
        highest_earning_country = max(country_percentages, key=country_percentages.get)
        highest_earning_country_percentage = round(country_percentages[highest_earning_country], 1)
    else:
        highest_earning_country = None
        highest_earning_country_percentage = 0.0

    # 9. Identify the most popular occupation for those who earn >50K in India.
    india_rich = df[(df['native-country'] == 'India') & (df['salary'] == '>50K')]
    if len(india_rich) > 0:
        top_IN_occupation = india_rich['occupation'].value_counts().idxmax()
    else:
        top_IN_occupation = None

    # Prepare result dictionary
    result = {
        'race_count': race_count,
        'average_age_men': average_age_men,
        'percentage_bachelors': percentage_bachelors,
        'higher_education_rich': higher_education_rich_percent,
        'lower_education_rich': lower_education_rich_percent,
        'min_work_hours': min_work_hours,
        'rich_percentage_min_workers': rich_percentage,
        'highest_earning_country': highest_earning_country,
        'highest_earning_country_percentage': highest_earning_country_percentage,
        'top_IN_occupation': top_IN_occupation,
    }

    if print_data:
        print("Number of each race:\n", result['race_count'], "\n")
        print("Average age of men:", result['average_age_men'])
        print(f"Percentage with Bachelors degrees: {result['percentage_bachelors']}%")
        print(f"Percentage with higher education that earn >50K: {result['higher_education_rich']}%")
        print(f"Percentage without higher education that earn >50K: {result['lower_education_rich']}%")
        print(f"Min work time: {result['min_work_hours']} hours/week")
        print(f"Percentage of rich among those who work fewest hours: {result['rich_percentage_min_workers']}%")
        print(f"Country with highest percentage of rich: {result['highest_earning_country']} ({result['highest_earning_country_percentage']}%)")
        print(f"Top occupations in India for those earning >50K: {result['top_IN_occupation']}\n")

    return result


if __name__ == '__main__':
    calculate_demographic_data()
