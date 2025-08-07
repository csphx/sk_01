#!/usr/bin/env python3
"""
Time Difference Calculator

A command line program that accepts two time arguments in hh:mm:ss format
and calculates the difference in seconds.

Usage: python time_diff.py <time1> <time2>
Example: python time_diff.py 14:30:45 16:25:30
"""

import sys
import re


def validate_time_format(time_str):
    """
    Validate if the time string is in correct hh:mm:ss format.
    
    Args:
        time_str (str): Time string to validate
        
    Returns:
        bool: True if valid, False otherwise
    """
    # Check if format matches hh:mm:ss pattern
    pattern = r'^([0-1]?\d|2[0-3]):([0-5]?\d):([0-5]?\d)$'
    match = re.match(pattern, time_str)
    
    if not match:
        return False
    
    hours, minutes, seconds = match.groups()
    
    # Additional validation for ranges
    hours = int(hours)
    minutes = int(minutes)
    seconds = int(seconds)
    
    # Validate ranges
    if hours < 0 or hours > 23:
        return False
    if minutes < 0 or minutes > 59:
        return False
    if seconds < 0 or seconds > 59:
        return False
    
    return True


def time_to_seconds(time_str):
    """
    Convert time in hh:mm:ss format to total seconds.
    
    Args:
        time_str (str): Time string in hh:mm:ss format
        
    Returns:
        int: Total seconds
        
    Raises:
        ValueError: If time format is invalid
    """
    if not validate_time_format(time_str):
        raise ValueError(f"Invalid time format: {time_str}. Expected hh:mm:ss (24-hour format)")
    
    try:
        hours, minutes, seconds = map(int, time_str.split(':'))
        total_seconds = (hours * 3600) + (minutes * 60) + seconds
        return total_seconds
    except ValueError as e:
        raise ValueError(f"Error parsing time {time_str}: {e}")


def calculate_time_difference(time1, time2):
    """
    Calculate the difference between two times in seconds.
    
    Args:
        time1 (str): First time in hh:mm:ss format
        time2 (str): Second time in hh:mm:ss format
        
    Returns:
        int: Difference in seconds (time1 - time2)
    """
    seconds1 = time_to_seconds(time1)
    seconds2 = time_to_seconds(time2)
    
    return seconds1 - seconds2


def main():
    """
    Main function to handle command line arguments and execute the program.
    """
    # Check if correct number of arguments provided
    if len(sys.argv) != 3:
        print("Usage: python time_diff.py <time1> <time2>")
        print("Example: python time_diff.py 14:30:45 16:25:30")
        print("Time format: hh:mm:ss (24-hour format)")
        sys.exit(1)
    
    time1 = sys.argv[1]
    time2 = sys.argv[2]
    
    try:
        # Calculate the difference
        difference = calculate_time_difference(time1, time2)
        
        # Display the result
        print(f"Time 1: {time1}")
        print(f"Time 2: {time2}")
        print(f"Difference: {difference} seconds")
        
        if difference > 0:
            print(f"Time 1 is {difference} seconds after Time 2")
        elif difference < 0:
            print(f"Time 1 is {abs(difference)} seconds before Time 2")
        else:
            print("Both times are identical")
            
    except ValueError as e:
        print(f"Error: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"Unexpected error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()