import pandas as pd
import csv
from csv import writer
import time
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
from datetime import datetime

# Get Google CSE Credentials and build service
file = open(r"C:\Users\perri\OneDrive\Documents\CODE\_Credentials\credentialsJPSearch-SearchEngineID.txt","r")
cse_id=file.read()
file.close()
file = open(r"C:\Users\perri\OneDrive\Documents\CODE\_Credentials\credJPSearch-CustomSearchAPIKey.txt","r")
api_key = file.read()
file.close()
service = build('customsearch', 'v1', developerKey=api_key)

# create output file
outputcolumns = ['Company Name', 'Search Term', 'Link','Title']
current_datetime = datetime.now().strftime("%Y-%m-%d %H-%M")
filename = current_datetime +" - outputGoogleAPI.csv"
with open(filename,'w',newline='') as f:
        dfwriter = csv.DictWriter(f, delimiter=',',fieldnames=outputcolumns)
        dfwriter.writeheader()
f.close()

# Hardcoded or input keywords added to company name for search term
keywords = " Canada Mining Mine Company Home Homepage landing"
# keywords = input("Keywords to include with company names")

# Read company namelist into dataframe
df = pd.read_csv('20231031 1125  Canada Mining+ Company List.csv', on_bad_lines='skip',names=["Company Name","Search Term"])
df = df.astype(str)



# Iterate through dataframa
with open(filename,'a',newline='') as f:
        csv_writer = writer(f)
        for index,row in df.iterrows():
                # Create Search Term
                delay = 2
                time.sleep(delay)
                df.at[index,'Search Term'] = df.at[index,'Company Name']+keywords
                query = df.at[index,'Search Term']
                max_tries = 3
                try:
                        results = service.cse().list(q=query, cx=cse_id).execute()
                except HttpError as e:
                        # print(e)
                        print("HttpError to Delay Loop")
                        # Handle API-related errors
                        # print(f'API Error: {e}')
                        for j in range(1, max_tries):
                                if j == max_tries - 1:
                                        print("Delay did not work for "+query)
                                else:
                                        delay = 5 ** j
                                        print("New delay = "+str(delay)+" s.")
                                        time.sleep(delay)
                                        results = service.cse().list(q=query, cx=cse_id).execute()
                finally:
                        if not results == 'None':
                                items = results.get('items',[])
                                for item in items:
                                        # print(result)
                                        title = item.get('title',"").encode('ascii', 'ignore').decode('ascii')
                                        link = item.get('link',"").encode('ascii', 'ignore').decode('ascii')
                                        # print(link)
                                        columns = [df.at[index,'Company Name'], query, link, title]
                                        csv_writer.writerow(columns)