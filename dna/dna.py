import csv
import sys
import readline

def main():

    # TODO: Check for command-line usage
    if len(sys.argv) != 3:
        print("Usage:")
        sys.exit(1)

    # TODO: Read database file into a variable
    try:
        databases_f = open(sys.argv[1])

    except:
        print("Usege: file", sys.argv[1], "cannot be open")
        sys.exit(2)

    # TODO: Read DNA sequence file into a variable
    try:
        dna_f = open(sys.argv[2])

    except:
        print("Usege: file", sys.argv[2], "cannot be open")
        sys.exit(3)

    # TODO: Find longest match of each STR in DNA sequence
    sequence = str(next(dna_f))
    subsequence = next(csv.reader(databases_f))
    longest = []
    for i in range(len(subsequence)):
        if i > 0:
            longest.append(longest_match(sequence, subsequence[i]))
    dna_f.close
    # s = []
    # subsequence1 = next(csv.reader(databases_f))
    # for r in subsequence1:
    #     s.append(r)
    databases_f.close
    # print(longest)
    # print(subsequence)
    # print(len(sequence))
    # print(sequence)


    # TODO: Check database for matching profiles
    rows = []
    file = open(sys.argv[1])
    reader = csv.DictReader(file)
    for row in reader:
        rows.append(row)

    for row in rows:
        for key, value in row.items():
            if value.isdigit():
                row[key] = int(value)

    rowsx = rows[0 : ]
    for row in rowsx:
        # print(row.values())
        if list(row.values())[1 : ] == longest:
            print(list(row.values())[0])
            return
# print(row["name"])
    # print(longest)
    print("No match")

    return


def longest_match(sequence, subsequence):
    """Returns length of longest run of subsequence in sequence."""

    # Initialize variables
    longest_run = 0
    subsequence_length = len(subsequence)
    sequence_length = len(sequence)

    # Check each character in sequence for most consecutive runs of subsequence
    for i in range(sequence_length):

        # Initialize count of consecutive runs
        count = 0

        # Check for a subsequence match in a "substring" (a subset of characters) within sequence
        # If a match, move substring to next potential match in sequence
        # Continue moving substring and checking for matches until out of consecutive matches
        while True:

            # Adjust substring start and end
            start = i + count * subsequence_length
            end = start + subsequence_length

            # If there is a match in the substring
            if sequence[start:end] == subsequence:
                count += 1

            # If there is no match in the substring
            else:
                break

        # Update most consecutive matches found
        longest_run = max(longest_run, count)

    # After checking for runs at each character in sequence, return longest run found
    return longest_run


main()
