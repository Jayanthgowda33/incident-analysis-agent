import csv

def parse_metrics(file_path):
    data = []
    with open(file_path, "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            row["latency"] = int(row["latency"])
            row["error_rate"] = int(row["error_rate"])
            data.append(row)
    return data