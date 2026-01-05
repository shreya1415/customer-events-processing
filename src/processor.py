import copy
def processor(record):
  event_type = record['event_type']
  new_record = copy.deepcopy(record)
  if event_type == "cancel":
    new_record['churn_flag']=1
  else:
    new_record['churn_flag']=0
  return new_record

