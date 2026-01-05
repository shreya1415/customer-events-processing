import csv 
import sqlite3
def write_events(processed_records):
  with open("data/processed_events.csv", 'w', newline = '') as f:
    fieldnames = ['customer_id', 'event_type', 'event_date', 'plan','region','churn_flag']
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(processed_records)

def store_events_sqlite(processed_records):
  conn = sqlite3.connect("events.db")
  cursor = conn.cursor()

  cursor.execute("""
      create table if not exists customer_events(
                 customer_id INTEGER UNIQUE,
                 event_type TEXT,
                 event_date TEXT,
                 plan TEXT,
                 region TEXT,
                 churn_flag INTEGER
                 )
             """)
  for record in processed_records:
    print("Inserting:", record)
    cursor.execute(
      """
insert into customer_events (customer_id, event_type, event_date, plan, region, churn_flag)
values(?,?,?,?,?,?)""",
(
  record['customer_id'],
  record['event_type'],
  record['event_date'],
  record['plan'],
  record['region'],
  record['churn_flag']
)
    )

  conn.commit()
  conn.close()
