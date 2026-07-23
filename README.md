# Netflix Titles Data Cleaning and Preprocessing

This project is part of my Data Analytics Internship Task 1.

## Objective
To clean and prepare a raw dataset containing nulls, duplicates, and inconsistent formats, and produce a clean, structured dataset ready for analysis.

## Dataset
Netflix Movies and TV Shows Dataset

## Steps Performed
- Imported and explored the raw dataset
- Standardized column headers to lowercase with underscores
- Identified missing values across all columns
- Filled missing director, cast and country values with "Unknown"
- Filled missing rating values with the most frequent rating
- Dropped rows with missing date_added values
- Checked for and removed duplicate rows
- Standardized text values (type, country, rating)
- Converted date_added to a consistent dd-mm-yyyy date format
- Verified and fixed data types (release_year as int, date_added as date)
- Exported the cleaned dataset and a summary of changes

## Results
- Reduced missing values across all columns to zero.
- Verified the dataset had no duplicate rows after cleaning.
- Standardized inconsistent text and date formats.
- Produced a clean dataset ready for analysis or visualization.

## Tools Used
- Python
- Pandas

## Deliverables
- `netflix_titles.csv` — original raw dataset
- `netflix_titles_cleaned.csv` — cleaned dataset
- `cleaning_summary.txt` — short summary of changes made
- `task1_data_cleaning.py` — cleaning script
