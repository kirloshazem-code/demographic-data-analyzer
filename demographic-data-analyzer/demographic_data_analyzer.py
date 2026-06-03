import pandas as pd


def calculate_demographic_data(print_data=True):
    df = pd.read_csv("adult.data.csv")

    # Number of each race
    race_count = df["race"].value_counts()

    # Average age of men
    average_age_men = round(
        df[df["sex"] == "Male"]["age"].mean(), 1
    )

    # Percentage of people with Bachelor's degree
    percentage_bachelors = round(
        (
            df["education"] == "Bachelors"
        ).sum() / len(df) * 100,
        1
    )

    # Advanced education
    higher_education = df[
        df["education"].isin(
            ["Bachelors", "Masters", "Doctorate"]
        )
    ]

    lower_education = df[
        ~df["education"].isin(
            ["Bachelors", "Masters", "Doctorate"]
        )
    ]

    # Percentage earning >50K
    higher_education_rich = round(
        (
            higher_education["salary"] == ">50K"
        ).sum()
        / len(higher_education)
        * 100,
        1,
    )

    lower_education_rich = round(
        (
            lower_education["salary"] == ">50K"
        ).sum()
        / len(lower_education)
        * 100,
        1,
    )

    # Minimum work hours
    min_work_hours = df["hours-per-week"].min()

    # Rich percentage among minimum workers
    min_workers = df[
        df["hours-per-week"] == min_work_hours
    ]

    rich_percentage = round(
        (
            min_workers["salary"] == ">50K"
        ).sum()
        / len(min_workers)
        * 100,
        1,
    )

    # Country with highest percentage of >50K earners
    countries = df["native-country"].unique()

    highest_earning_country = ""
    highest_earning_country_percentage = 0

    for country in countries:
        country_df = df[
            df["native-country"] == country
        ]

        percentage = (
            (
                country_df["salary"] == ">50K"
            ).sum()
            / len(country_df)
            * 100
        )

        if percentage > highest_earning_country_percentage:
            highest_earning_country_percentage = percentage
            highest_earning_country = country

    highest_earning_country_percentage = round(
        highest_earning_country_percentage,
        1,
    )

    # Most popular occupation in India among >50K earners
    top_IN_occupation = (
        df[
            (df["native-country"] == "India")
            & (df["salary"] == ">50K")
        ]["occupation"]
        .value_counts()
        .idxmax()
    )

    if print_data:
        print("Number of each race:\n", race_count)
        print("Average age of men:", average_age_men)
        print(
            "Percentage with Bachelors degrees:",
            percentage_bachelors,
        )
        print(
            "Percentage with higher education that earn >50K:",
            higher_education_rich,
        )
        print(
            "Percentage without higher education that earn >50K:",
            lower_education_rich,
        )
        print(
            "Min work time:",
            min_work_hours,
            "hours/week",
        )
        print(
            "Percentage of rich among those who work fewest hours:",
            rich_percentage,
        )
        print(
            "Country with highest percentage of rich:",
            highest_earning_country,
        )
        print(
            "Highest percentage of rich people in country:",
            highest_earning_country_percentage,
        )
        print(
            "Top occupations in India:",
            top_IN_occupation,
        )

    return {
        "race_count": race_count,
        "average_age_men": average_age_men,
        "percentage_bachelors": percentage_bachelors,
        "higher_education_rich": higher_education_rich,
        "lower_education_rich": lower_education_rich,
        "min_work_hours": min_work_hours,
        "rich_percentage": rich_percentage,
        "highest_earning_country": highest_earning_country,
        "highest_earning_country_percentage": highest_earning_country_percentage,
        "top_IN_occupation": top_IN_occupation,
    }