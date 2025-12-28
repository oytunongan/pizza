import sys, csv
from tabulate import tabulate

if len(sys.argv) < 2:
    print("Too few coomand-line arguments")
    sys.exit(1)
elif len(sys.argv) > 2:
    print("Too many coomand-line arguments")
    sys.exit(1)
elif len(sys.argv) == 2 and sys.argv[1][-4:] == ".csv":
    try:
        table = []
        headers = []
        with open(sys.argv[1]) as f:
            reader = csv.DictReader(f)
            for row in reader:
                headers = list(row.keys())
                items = []
                for i in range(len(headers)):
                    items.append(row[headers[i]])
                table.append(items)
        print(tabulate(table, headers, tablefmt="grid"))
    except FileNotFoundError:
        print("File does not exist")
        sys.exit(1)
else:
    print("Not a CSV file")
    sys.exit(1)
