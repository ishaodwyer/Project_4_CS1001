from data import CountyDemographics

# 1 Total Population
# Purpose: Compute the combined 2014 population across a list of counties
# Input: counties
# Output: Total sum of 2014 population
def population_total(counties: list[CountyDemographics]) -> int:
    sum = 0
    for i in counties:
        sum += i.population["2014 Population"]
    return sum


# 2 Filter Counties by State
# Purpose: Filter counties matching a given two-letter state abbreviation
# Input: counties
# Output: Counties list filtered by state
def filter_by_state(counties: list[CountyDemographics], state: str) -> list[CountyDemographics]:
    list_county = []
    for i in counties:
        if state == i.state:
            list_county.append(i)
    return list_county


# 3 Calculate Sub-Populations

# Purpose: Estimate total 2014 sub-population for a given education key across counties
# Input: counties
# Output: Estimated sub-population
def population_by_education(counties: list[CountyDemographics], key: str) -> float:
    total = 0.0
    for i in counties:
        if key in i.education:
            total += i.education[key] * i.population["2014 Population"] / 100
    return total

# Purpose: Estimate total 2014 sub-population for a given ethnicity key across counties
# Input: counties
# Output: Estimated sub-population
def population_by_ethnicity(counties: list[CountyDemographics], key: str) -> float:
    total = 0.0
    for i in counties:
        if key in i.ethnicities:
            total += i.ethnicities[key] * i.population["2014 Population"] / 100
    return total

# Purpose: Estimate total 2014 sub-population living below the poverty level across counties
# Input: counties
# Output: Estimated sub-population below poverty level
def population_below_poverty_level(counties: list[CountyDemographics]) -> float:
    total = 0.0
    for i in counties:
        key = "Persons Below Poverty Level"
        if key in i.income:
            total += i.income[key] * i.population["2014 Population"] / 100
    return total


# 4 Calculate Overall Percentages

# Purpose: Calculate the population-weighted percentage for an education key across counties
# Input: counties
# Output: Overall percentage 
def percent_by_education(counties: list[CountyDemographics], key: str) -> float:
    total = population_total(counties)
    if total == 0:
        return 0.0
    return (population_by_education(counties, key) / total) * 100

# Purpose: Calculate the population-weighted percentage for an ethnicity key across counties
# Input: counties
# Output: Overall percentage
def percent_by_ethnicity(counties: list[CountyDemographics], key: str) -> float:
    total = population_total(counties)
    if total == 0:
        return 0.0
    return (population_by_ethnicity(counties, key) / total) * 100

# Purpose: Calculate the population-weighted percentage below poverty level across counties
# Input: counties
# Output: Overall percentage below the poverty level
def percent_below_poverty_level(counties: list[CountyDemographics]) -> float:
    total = population_total(counties)
    if total == 0:
        return 0.0
    return (population_below_poverty_level(counties) / total) * 100


# 5 Filter Counties by Demographic Thresholds

# Purpose: Filter counties where an education key percentage is strictly greater than threshold
# Input: counties
# Output: Filtered counties
def education_greater_than(counties: list[CountyDemographics], key: str, threshold: float) -> list[CountyDemographics]:
    list = []
    for i in counties:
        if key in i.education and i.education[key] > threshold:
            list.append(i)
    return list

# Purpose: Filter counties where an education key percentage is strictly less than threshold
# Input: counties
# Output: Filtered counties
def education_less_than(counties: list[CountyDemographics], key: str, threshold: float) -> list[CountyDemographics]:
    list = []
    for i in counties:
        if key in i.education and i.education[key] < threshold:
            list.append(i)
    return list

# Purpose: Filter counties where an ethnicity key percentage is strictly greater than threshold
# Input: counties
# Output: Filtered counties
def ethnicity_greater_than(counties: list[CountyDemographics], key: str, threshold: float) -> list[CountyDemographics]:
    list = []
    for i in counties:
        if key in i.ethnicities and i.ethnicities[key] > threshold:
            list.append(i)
    return list

# Purpose: Filter counties where an ethnicity key percentage is strictly less than threshold
# Input: counties
# Output: Filtered counties
def ethnicity_less_than(counties: list[CountyDemographics], key: str, threshold: float) -> list[CountyDemographics]:
    list = []
    for i in counties:
        if key in i.ethnicities and i.ethnicities[key] < threshold:
            list.append(i)
    return list

# Purpose: Filter counties where poverty level percentage is strictly greater than threshold
# Input: counties
# Output: Filtered counties
def below_poverty_level_greater_than(counties: list[CountyDemographics], threshold: float) -> list[CountyDemographics]:
    list = []
    for i in counties:
        key = "Persons Below Poverty Level"
        if key in i.income and i.income[key] > threshold:
            list.append(i)
    return list

# Purpose: Filter counties where poverty level percentage is strictly less than threshold
# Input: counties
# Output: Filtered counties
def below_poverty_level_less_than(counties: list[CountyDemographics], threshold: float) -> list[CountyDemographics]:
    list = []
    for i in counties:
        key = "Persons Below Poverty Level"
        if key in i.income and i.income[key] < threshold:
            list.append(i)
    return list