#!/bin/bash

echo "Time Difference Calculator - Test Examples"
echo "=========================================="
echo

echo "Test 1: Basic positive difference"
python time_diff.py 16:25:30 14:30:45
echo

echo "Test 2: Basic negative difference"
python time_diff.py 14:30:45 16:25:30
echo

echo "Test 3: Identical times"
python time_diff.py 12:00:00 12:00:00
echo

echo "Test 4: Edge case - end of day vs start of day"
python time_diff.py 23:59:59 00:00:00
echo

echo "Test 5: Small time difference"
python time_diff.py 01:30:15 01:25:10
echo

echo "Test 6: Single digit inputs"
python time_diff.py 9:5:3 8:4:2
echo

echo "Test 7: Error handling - Invalid hour"
python time_diff.py 25:00:00 12:00:00
echo

echo "Test 8: Error handling - Invalid format"
python time_diff.py "invalid" 12:00:00
echo

echo "Test 9: Error handling - Missing arguments"
python time_diff.py
echo