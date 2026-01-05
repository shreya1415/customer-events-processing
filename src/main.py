from reader import read_events
from validator import(validate_date_format, validate_event_type, validate_required_fields)
from processor import processor
from storage import write_events, store_events_sqlite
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
      processed_record = processor(record)
      valid_records.append(processed_record)
  write_events(valid_records)
  store_events_sqlite(valid_records)
  print("Total records: ",len(records))
  print("Valid records: ",len(valid_records))
  print("Invalid records: ",len(invalid_records))

if __name__=="__main__":
  main()