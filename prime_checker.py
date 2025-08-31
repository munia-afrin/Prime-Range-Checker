import csv

# Function to check prime
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

# Read input.csv
with open("input.csv", "r") as infile:
    reader = csv.reader(infile)
    for row in reader:
        start, end = map(int, row)
        
        primes = [n for n in range(start, end+1) if is_prime(n)]
        count = len(primes)

# Write output.csv
with open("output.csv", "w", newline="") as outfile:
    writer = csv.writer(outfile)
    writer.writerow(["Start", "End", "Prime Count"])
    writer.writerow([start, end, count])
