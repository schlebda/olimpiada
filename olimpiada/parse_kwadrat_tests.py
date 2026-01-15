#!/usr/bin/env python3
"""Parse kwadrat magiczny test data and generate individual test files."""

def parse_and_generate_tests():
    input_file = "testy_kwadrat_magiczny.txt"
    output_dir = "XX-OIJ/kwadrat/kwa_tests"

    with open(input_file, 'r', encoding='utf-8') as f:
        content = f.read()

    # Split by test pairs
    pairs = content.split('=== Para ')[1:]  # Skip the header

    print(f"Found {len(pairs)} test pairs")

    for pair_data in pairs:
        lines = pair_data.split('\n')
        pair_num = int(lines[0].split('===')[0].strip())

        # Find WEJŚCIE and WYJŚCIE sections
        input_start = None
        output_start = None

        for i, line in enumerate(lines):
            if line.strip() == 'WEJŚCIE:':
                input_start = i + 1
            elif line.strip() == 'WYJŚCIE:':
                output_start = i + 1
                break

        # Extract input (5 lines between WEJŚCIE and WYJŚCIE)
        input_lines = []
        for i in range(input_start, output_start - 1):
            if lines[i].strip() and not lines[i].startswith('==='):
                input_lines.append(lines[i])

        # Extract output (from WYJŚCIE to next === or end)
        output_lines = []
        for i in range(output_start, len(lines)):
            if lines[i].startswith('==='):
                break
            if lines[i].strip():  # Only non-empty lines
                output_lines.append(lines[i])

        # Generate filenames: kwa0a.in, kwa0a.out format
        test_name = f"kwa{pair_num-1}a"

        # Write input file
        input_path = f"{output_dir}/{test_name}.in"
        with open(input_path, 'w', encoding='utf-8') as f:
            f.write('\n'.join(input_lines) + '\n')

        # Write output file
        output_path = f"{output_dir}/{test_name}.out"
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write('\n'.join(output_lines) + '\n')

        print(f"Created {test_name}.in and {test_name}.out")

if __name__ == '__main__':
    parse_and_generate_tests()
