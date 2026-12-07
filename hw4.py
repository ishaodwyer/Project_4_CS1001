import sys
import build_data
import hw3
import math
from data import CountyDemographics

supported_fields = ["Education.Bachelor's Degree or Higher", "Education.High School or Higher", "Ethnicities.American Indian and Alaska Native Alone", "Ethnicities.Asian Alone", "Ethnicities.Black Alone", "Ethnicities.Hispanic or Latino", "Ethnicities.Native Hawaiian and Other Pacific Islander Alone", "Ethnicities.Two or More Races", "Ethnicities.White Alone", "Ethnicities.White Alone, not Hispanic or Latino", "Income.Persons Below Poverty Level"]

# Purpose: Splits and validates an operation
# Input: String containing an operation
# Output: List containing the operation and arguments
def parse_operation(line: str) -> list[str | float]:
    fields = line.split(":")
    fields = [i.strip() for i in fields]
    operation = fields[0]
    if operation in ["display", "population-total"]:
        if len(fields) != 1:
            raise ValueError("Incorrect number of arguments")
    elif operation == "filter-state":
        if len(fields) != 2:
            raise ValueError("Incorrect number of arguments")
        if fields[1] == "":
            raise ValueError("Missing state abbreviation")
    elif operation in ["filter-gt", "filter-lt"]:
        if len(fields) != 3:
            raise ValueError("Incorrect number of arguments")
        if fields[1] not in supported_fields:
            raise ValueError("Unsupported field")
        fields[2] = float(fields[2])
        if not math.isfinite(fields[2]):
            raise ValueError("Invalid numeric argument")
    elif operation in ["population", "percent"]:
        if len(fields) != 2:
            raise ValueError("Incorrect number of arguments")
        if fields[1] not in supported_fields:
            raise ValueError("Unsupported field")
    else:
        raise ValueError("Unknown operation")
    return fields


# Purpose: Filter counties based on a demographic threshold
# Input: Counties, operation, field, and threshold
# Output: Filtered list of counties
def filter_counties(counties: list[CountyDemographics], operation: str, field: str, threshold: float) -> list[CountyDemographics]:
    category, key = field.split(".")
    if operation == "filter-gt":
        if category == "Education":
            return hw3.education_greater_than(counties, key, threshold)
        elif category == "Ethnicities":
            return hw3.ethnicity_greater_than(counties, key, threshold)
        else:
            return hw3.below_poverty_level_greater_than(counties, threshold)
    else:
        if category == "Education":
            return hw3.education_less_than(counties, key, threshold)
        elif category == "Ethnicities":
            return hw3.ethnicity_less_than(counties, key, threshold)
        else:
            return hw3.below_poverty_level_less_than(counties, threshold)


# Purpose: Calculate the estimated population for a field
# Input: Counties and demographic field
# Output: Estimated population
def population_for_field(counties: list[CountyDemographics], field: str) -> float:
    category, key = field.split(".")
    if category == "Education":
        return hw3.population_by_education(counties, key)
    elif category == "Ethnicities":
        return hw3.population_by_ethnicity(counties, key)
    else:
        return hw3.population_below_poverty_level(counties)


# Purpose: Calculate the population-weighted percentage
# Input: Counties and demographic field
# Output: Overall percentage
def percentage_for_field(counties: list[CountyDemographics], field: str) -> float:
    if hw3.population_total(counties) == 0:
        raise ValueError("Total population is zero")
    category, key = field.split(".")
    if category == "Education":
        return hw3.percent_by_education(counties, key)
    elif category == "Ethnicities":
        return hw3.percent_by_ethnicity(counties, key)
    else:
        return hw3.percent_below_poverty_level(counties)


# Purpose: Execute a parsed operation
# Input: Current counties and parsed operation
# Output: Updated list of counties
def execute_operation(counties: list[CountyDemographics], fields: list[str | float]) -> list[CountyDemographics]:
    operation = str(fields[0])
    if operation == "display":
        for county in counties:
            print(county)
    elif operation == "filter-state":
        state = str(fields[1])
        counties = hw3.filter_by_state(counties, state)
        print(f"Filter: state == {state} ({len(counties)} entries)")
    elif operation in ["filter-gt", "filter-lt"]:
        field = str(fields[1])
        threshold = float(fields[2])
        counties = filter_counties(counties, operation, field, threshold)
        if operation == "filter-gt":
            comparison = "gt"
        else:
            comparison = "lt"
        print(f"Filter: {field} {comparison} {threshold} ({len(counties)} entries)")
    elif operation == "population-total":
        total = hw3.population_total(counties)
        print(f"2014 population: {total}")
    elif operation == "population":
        field = str(fields[1])
        total = population_for_field(counties, field)
        print(f"2014 {field} population: {total}")
    elif operation == "percent":
        field = str(fields[1])
        percentage = percentage_for_field(counties, field)
        print(f"2014 {field} percentage: {percentage}")
    return counties


# Purpose: Runs the hw4 program from the command line
# Input: None, but reads command-line arguments
# Output: None, but prints results and errors
def main() -> None:
    if len(sys.argv) != 2:
        print("Error: Please provide one operations file.")
        return None
    filename = sys.argv[1]
    counties = build_data.get_data()
    print(f"Initial number of entries: {len(counties)}")
    try:
        with open(filename, "r") as f:
            for line_number, line in enumerate(f, start=1):
                line = line.strip()
                if line == "":
                    continue
                try:
                    fields = parse_operation(line)
                    counties = execute_operation(counties, fields)
                except ValueError as error:
                    print(f"Error on line {line_number}: {error}")
    except OSError:
        print(f"Error: Cannot open {filename}")
        
if __name__ == "__main__":
    main()