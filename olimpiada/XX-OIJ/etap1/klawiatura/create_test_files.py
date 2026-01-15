import re

# Read the test file
with open('/Users/lukasz.chlebda/Documents/DEV/szymon-python/olimpiada/XX-OIJ/testy_klawiatura.txt', 'r', encoding='utf-8') as f:
    content = f.read()

# Split by test pairs
pairs = re.split(r'=== Para (\d+) ===', content)

# Remove the header (first element)
pairs = pairs[1:]

# Process pairs
for i in range(0, len(pairs), 2):
    if i + 1 >= len(pairs):
        break

    test_num = int(pairs[i])
    test_content = pairs[i + 1]

    # Extract input and output
    input_match = re.search(r'WEJŚCIE:\n(.*?)\n\n', test_content, re.DOTALL)
    output_match = re.search(r'WYJŚCIE:\n(.*?)\n\n', test_content, re.DOTALL)

    if input_match and output_match:
        input_text = input_match.group(1)
        output_text = output_match.group(1)

        # Create file names (0-indexed with 'a' suffix like in chw_tests)
        input_filename = f'/Users/lukasz.chlebda/Documents/DEV/szymon-python/olimpiada/XX-OIJ/etap1/klawiatura/kla_tests/kla{test_num-1}a.in'
        output_filename = f'/Users/lukasz.chlebda/Documents/DEV/szymon-python/olimpiada/XX-OIJ/etap1/klawiatura/kla_tests/kla{test_num-1}a.out'

        # Write input file
        with open(input_filename, 'w', encoding='utf-8') as f:
            f.write(input_text + '\n')

        # Write output file
        with open(output_filename, 'w', encoding='utf-8') as f:
            f.write(output_text + '\n')

        print(f"Created test {test_num-1}: kla{test_num-1}a.in and kla{test_num-1}a.out")

print(f"\nTotal tests created: {len(pairs) // 2}")
