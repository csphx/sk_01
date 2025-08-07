# Time Difference Calculator

A simple Python command line program that calculates the difference between two times in seconds.

## Usage

```bash
python time_diff.py <time1> <time2>
```

Or as an executable:

```bash
./time_diff.py <time1> <time2>
```

## Time Format

- Times must be in **24-hour format**: `hh:mm:ss`
- Hours: 00-23
- Minutes: 00-59
- Seconds: 00-59
- Single digits are acceptable (e.g., `9:5:3` is valid)

## Examples

```bash
# Positive difference (time1 is after time2)
python time_diff.py 16:25:30 14:30:45
# Output: Difference: 6885 seconds

# Negative difference (time1 is before time2)
python time_diff.py 14:30:45 16:25:30
# Output: Difference: -6885 seconds

# Identical times
python time_diff.py 12:00:00 12:00:00
# Output: Difference: 0 seconds
```

## Features

- **Accurate calculation**: Converts times to seconds and calculates exact difference
- **Negative differences**: Shows negative values when first time is before second time
- **Input validation**: Validates time format and ranges
- **Clear output**: Shows both times, difference in seconds, and descriptive message
- **Error handling**: Provides helpful error messages for invalid inputs

## Calculation Method

The program converts each time to total seconds using the formula:
```
total_seconds = (hours × 3600) + (minutes × 60) + seconds
```

Then calculates the difference as:
```
difference = time1_seconds - time2_seconds
```

## Testing

Run the included test examples:
```bash
./test_examples.sh
```

This will demonstrate various use cases and error handling scenarios.