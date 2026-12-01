"""
US Bikeshare Data Explorer.

Interactive command-line program that loads bike share trip data for
Chicago, New York City or Washington, filters it by month and day of
the week, and prints descriptive statistics about travel times,
stations, trip durations and users.

Usage:
    python bikeshare.py
"""
import time
import pandas as pd
import numpy as np

CITY_DATA = { 'chicago': 'chicago.csv',
              'new york city': 'new_york_city.csv',
              'washington': 'washington.csv' }


SEPARATOR_WIDTH = 40


def print_separator():
    """Prints a horizontal line to separate output sections."""
    print('-' * SEPARATOR_WIDTH)


MONTHS = ['january', 'february', 'march', 'april', 'may', 'june']
DAYS = ['monday', 'tuesday', 'wednesday', 'thursday', 'friday', 'saturday', 'sunday']


def ask_choice(prompt, options):
    """Asks until the user enters one of the given options and returns it in lower case."""
    while True:
        answer = input(prompt).strip().lower()
        if answer in options:
            return answer
        print('Sorry, "{}" is not a valid choice. Please try again.'.format(answer))


def get_filters():
    """
    Asks user to specify a city, month, and day to analyze.

    Returns:
        (str) city - name of the city to analyze
        (str) month - name of the month to filter by, or "all" to apply no month filter
        (str) day - name of the day of week to filter by, or "all" to apply no day filter
    """
    print('Hello! Let\'s explore some US bikeshare data!')
       # get user input for city (chicago, new york city, washington). HINT: Use a while loop to handle invalid inputs
    city = ask_choice('Would you like to see data for Chicago, New York City, or Washington?\n',
                      list(CITY_DATA))

    # get user input for month (all, january, february, ... , june)
    month = ask_choice('Which month? January, February, March, April, May, June or all?\n',
                       MONTHS + ['all'])

    # get user input for day of week (all, monday, tuesday, ... sunday)
    day = ask_choice('Which day? Monday, Tuesday, ... Sunday or all?\n',
                     DAYS + ['all'])


    print('-'*40)
    return city, month, day


def load_data(city, month, day):
    """
    Loads data for the specified city and filters by month and day if applicable.

    Args:
        (str) city - name of the city to analyze
        (str) month - name of the month to filter by, or "all" to apply no month filter
        (str) day - name of the day of week to filter by, or "all" to apply no day filter
    Returns:
        df - Pandas DataFrame containing city data filtered by month and day
    """

    df = pd.read_csv(CITY_DATA[city], parse_dates=['Start Time', 'End Time'])
    df['month'] = df['Start Time'].dt.month
    df['day_of_week'] = df['Start Time'].dt.day_name().str.lower()

    if month != 'all':
        df = df[df['month'] == MONTHS.index(month) + 1]
    if day != 'all':
        df = df[df['day_of_week'] == day]

    return df


def time_stats(df):
    """Displays statistics on the most frequent times of travel."""

    print('\nCalculating The Most Frequent Times of Travel...\n')
    start_time = time.time()

    # display the most common month
    print('Most common month:', MONTHS[df['month'].mode()[0] - 1].title())

    # display the most common day of week
    print('Most common day of week:', df['day_of_week'].mode()[0].title())

    # display the most common start hour
    print('Most common start hour:', df['Start Time'].dt.hour.mode()[0])


    print("\nThis took %s seconds." % (time.time() - start_time))
    print('-'*40)


def station_stats(df):
    """Displays statistics on the most popular stations and trip."""

    print('\nCalculating The Most Popular Stations and Trip...\n')
    start_time = time.time()

    # display most commonly used start station
    print('Most common start station:', df['Start Station'].mode()[0])

    # display most commonly used end station
    print('Most common end station:', df['End Station'].mode()[0])

    # display most frequent combination of start station and end station trip
    trip = (df['Start Station'] + ' -> ' + df['End Station']).mode()[0]
    print('Most common trip:', trip)

    print("\nThis took %s seconds." % (time.time() - start_time))
    print('-'*40)


def trip_duration_stats(df):
    """Displays statistics on the total and average trip duration."""

    print('\nCalculating Trip Duration...\n')
    start_time = time.time()

    # display total travel time
    print('Total travel time (hours):', round(df['Trip Duration'].sum() / 3600, 1))

    # display mean travel time
    print('Mean travel time (minutes):', round(df['Trip Duration'].mean() / 60, 1))

    print("\nThis took %s seconds." % (time.time() - start_time))
    print('-'*40)


def user_stats(df):
    """Displays statistics on bikeshare users."""

    print('\nCalculating User Stats...\n')
    start_time = time.time()

    # Display counts of user types
    print(df['User Type'].value_counts().to_string(), '\n')

    # Display counts of gender
    if 'Gender' in df:
        print(df['Gender'].value_counts().to_string(), '\n')

    # Display earliest, most recent, and most common year of birth
    if 'Birth Year' in df:
        print('Earliest birth year:', int(df['Birth Year'].min()))
        print('Most recent birth year:', int(df['Birth Year'].max()))
        print('Most common birth year:', int(df['Birth Year'].mode()[0]))

    print("\nThis took %s seconds." % (time.time() - start_time))
    print('-'*40)


def main():
    while True:
        city, month, day = get_filters()
        df = load_data(city, month, day)

        time_stats(df)
        station_stats(df)
        trip_duration_stats(df)
        user_stats(df)

        restart = input('\nWould you like to restart? Enter yes or no.\n')
        if restart.lower() != 'yes':
            break


if __name__ == "__main__":
	main()
