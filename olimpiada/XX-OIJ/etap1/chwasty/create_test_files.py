#!/usr/bin/env python3
"""Script to parse test data and create individual test files."""

import os
import re

def parse_tests(filename):
    """Parse the test file and extract input/output pairs."""
    with open(filename, 'r', encoding='utf-8') as f:
        content = f.read()

    # Split by test pairs
    test_blocks = re.split(r'=== Para \d+ ===', content)
    test_blocks = [block.strip() for block in test_blocks if block.strip()]

    tests = []
    for block in test_blocks:
        # Find WEJŚCIE section (also handle typo WEJÍCIE with Í)
        input_match = re.search(r'WEJ[ŚÍ]CIE:(.*?)(?=WYJŚCIE:)', block, re.DOTALL)
        # Find WYJŚCIE section
        output_match = re.search(r'WYJŚCIE:(.*?)$', block, re.DOTALL)

        if input_match and output_match:
            input_text = input_match.group(1).strip()
            output_text = output_match.group(1).strip()
            tests.append((input_text, output_text))

    return tests

def create_test_files(tests, output_dir):
    """Create individual test files."""
    # Create output directory if it doesn't exist
    os.makedirs(output_dir, exist_ok=True)

    for i, (input_text, output_text) in enumerate(tests):
        # Create filenames (starting from 0, like dom0a.in)
        input_filename = os.path.join(output_dir, f'chw{i}a.in')
        output_filename = os.path.join(output_dir, f'chw{i}a.out')

        # Write input file
        with open(input_filename, 'w', encoding='utf-8') as f:
            f.write(input_text + '\n')

        # Write output file
        with open(output_filename, 'w', encoding='utf-8') as f:
            f.write(output_text + '\n')

        print(f'Created test {i}: {input_filename}, {output_filename}')

if __name__ == '__main__':
    script_dir = os.path.dirname(os.path.abspath(__file__))
    input_file = os.path.join(script_dir, 'testy_chwasty.txt')
    output_dir = os.path.join(script_dir, 'chw_tests')

    print(f'Parsing tests from: {input_file}')
    tests = parse_tests(input_file)
    print(f'Found {len(tests)} tests')

    print(f'Creating test files in: {output_dir}')
    create_test_files(tests, output_dir)
    print('Done!')
