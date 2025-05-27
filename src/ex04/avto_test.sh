#!/bin/bash

# Test script for to_dictionary.py

# Create a temporary file for the output
output_file=$(mktemp)

# Run the script and capture its output
python3 to_dictionary.py > "$output_file"

# Expected output lines (unordered)
expected_lines=(
"'25' : 'Russia'"
"'132' : 'France'"
"'132' : 'Germany'"
"'178' : 'Spain'"
"'162' : 'Italy'"
"'17' : 'Portugal'"
"'3' : 'Finland'"
"'2' : 'Hungary'"
"'28' : 'The Netherlands'"
"'610' : 'The USA'"
"'95' : 'The United Kingdom'"
"'83' : 'China'"
"'76' : 'Iran'"
"'65' : 'Turkey'"
"'34' : 'Belgium'"
"'28' : 'Canada'"
"'26' : 'Switzerland'"
"'25' : 'Brazil'"
"'14' : 'Austria'"
"'12' : 'Israel'"
)

# Check if all expected lines are present in the output
all_present=true
for line in "${expected_lines[@]}"; do
    if ! grep -Fxq "$line" "$output_file"; then
        echo "Error: Expected line not found: '$line'"
        all_present=false
    fi
done

# Check if there are no extra lines in the output
output_line_count=$(wc -l < "$output_file")
expected_line_count=${#expected_lines[@]}
if [ "$output_line_count" -ne "$expected_line_count" ]; then
    echo "Error: Output has $output_line_count lines, expected $expected_line_count"
    all_present=false
fi

# Check if all lines have the correct format
while IFS= read -r line; do
    if [[ ! "$line" =~ ^\'.*\'\ :\ \'.*\'$ ]]; then
        echo "Error: Line has incorrect format: '$line'"
        echo "Expected format: 'number' : 'country'"
        all_present=false
    fi
done < "$output_file"

# Clean up
rm "$output_file"

# Final result
if [ "$all_present" = true ]; then
    echo "Test passed: All lines are present with correct format"
    exit 0
else
    echo "Test failed: Some lines are missing or have incorrect format"
    exit 1
fi
