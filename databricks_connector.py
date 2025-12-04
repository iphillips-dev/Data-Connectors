import pandas as pd
from databricks import sql

conn = sql.connect(
    server_hostname="xxx-8bd11f7c-xxxx.cloud.databricks.com",          # not a real hostname look in markdown for where to locate this 
    http_path="/sql/1.0/warehouses/xxxxxxxxxxxx",                      # not a real http path look in markdown for how to locate this
    access_token="xxxxxx"                                              # in developer settings 
)

cursor = conn.cursor()                 #Creates a cursor object from your existing Databricks database connection (conn). //    (A cursor is what you use to send SQL commands to the database.)                

cursor.execute("SELECT * FROM samples.accuweather.forecast_daily_calendar_metric LIMIT 10")          #SQL query to Databricks through the cursor
result = cursor.fetchall()                         #Retrieves all rows returned by the query (as tuples)

# Get the column names from the cursor
columns = [col[0] for col in cursor.description]       # cursor. description pulls metadata about the fields. The for loop is pulling column names (col[0])

df = pd.DataFrame(result, columns=columns)       # Create the DataFrame with headers
 
cursor.close()                      #Closes the cursor so you are no longer holding an open SQL execution object.
conn.close()                        #Closes your database connection to Databricks

df
