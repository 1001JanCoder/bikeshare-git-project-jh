"# US Bikeshare Data Explorer

## Description

**US Bikeshare Data Explorer** is an interactive Python command-line program that loads bike share trip data for Chicago, New York City or Washington, filters it by month and day of
the week, and prints descriptive statistics about travel times,
stations, trip durations and users.

You choose a city and can filter the data by **month** and **day of the week**. The program then computes and shows descriptive statistics about how people use the bike share system:

- **Popular times of travel**: most common month, day of week and start hour
- **Popular stations and trips**: most common start station, end station and start/end combination
- **Trip duration**: total and average travel time
- **User info**: counts by user type and gender, plus earliest, most recent and most common birth year

After each analysis you can restart with a new filter.

## Files used

| File | Description |
|---|---|
| `bikeshare.py` | Main Python script with the interactive analysis |
| `chicago.csv` | Trip data for Chicago (not included in this repo) |
| `new_york_city.csv` | Trip data for New York City (not included in this repo) |
| `washington.csv` | Trip data for Washington (not included in this repo, no gender or birth year columns) |

> **Note:** The `.csv` data files are excluded from version control via `.gitignore` because they are large. Download them from the Udacity project resources and place them in the same folder as `bikeshare.py`.

## Installation

1. Install **Python 3** (3.8 or newer recommended).
2. Install the required packages: `pip install pandas numpy`
3. Clone this repository: `git clone https://github.com/1001JanCoder/bikeshare-git-project-jh.git`
4. Copy the city `.csv` files into the project folder.

## Usage

Run the script from your terminal:

```bash
python bikeshare.py
```

Then follow the prompts, for example:

```
Would you like to see data for Chicago, New York City, or Washington?
> new york city
Which month? January, February, March, April, May, June or all?
> march
Which day? Monday, Tuesday, ... Sunday or all?
> all
```
"### Code overview

| Function | Purpose |
|---|---|
| `get_filters()` | Asks the user for city, month and day |
| `load_data(city, month, day)` | Loads the city CSV and applies the filters |
| `time_stats(df)` | Most frequent month, day and start hour |
| `station_stats(df)` | Most popular start/end stations and trip |
| `trip_duration_stats(df)` | Total and mean travel time |
| `user_stats(df)` | User type, gender and birth year statistics |
| `main()` | Runs the analysis loop until the user quits |
"

### Troubleshooting

- **`FileNotFoundError`**: make sure the `.csv` files are in the same folder as `bikeshare.py`.
- **`ModuleNotFoundError: No module named 'pandas'`**: run `pip install pandas numpy`.
- **Missing gender or birth year statistics**: the Washington dataset has no such columns, so they are skipped.

## Contribution guidelines

Contributions are welcome! Please fork the repository, create a feature branch, commit your changes with descriptive messages, and open a pull request.

## Credits

- Project template and data provided by [Udacity](https://www.udacity.com/)
- [pandas documentation](https://pandas.pydata.org/docs/)

## Date created

December 1, 2026"