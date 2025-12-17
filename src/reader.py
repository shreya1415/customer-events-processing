import csv

def read_events(file_path):
  records = []
  with open(file_path, newline='') as f:
    reader = csv.DictReader(f)
    for line in reader:
      records.append(line)
  return records
