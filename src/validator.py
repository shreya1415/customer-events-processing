from datetime import date
def validate_required_fields(record):
  errors = []
  if not record.get('customer_id'):
    errors.append("Missing customer_id")

  if not record.get('event_type'):
    errors.append("Missing event_type")

  if not record.get('event_date'):
    errors.append("Missing event_date")
  return errors

def validate_event_type(record):
  errors = []
  valid_event_types = {'login', 'purchase', 'cancel'}
  event_type=record.get('event_type')
  if event_type not in valid_event_types:
    errors.append("Invalid event_type")
  return errors

def validate_date_format(record):
  errors = []
  event_date = record.get('event_date')
  try:
    date.fromisoformat(event_date)
  except ValueError:
    errors.append('Invalid event_date')
  return errors

