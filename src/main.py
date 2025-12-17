from reader import read_events
from validator import(validate_date_format, validate_event_type, validate_required_fields)

def main():
  records = read_events("data/raw_events.csv")

  valid_records = []
  invalid_records = []

  for record in records:
    errors = []
    errors+=validate_required_fields(record)
    errors+=validate_event_type(record)
    errors+=validate_date_format(record)

    if errors:
      invalid_records.append((record, errors))
    else:
      valid_records.append(record)
  print("Total records: ",len(records))
  print("Valid records: ",len(valid_records))
  print("Invalid records: ",len(invalid_records))

if __name__=="__main__":
  main()