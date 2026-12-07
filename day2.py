import csv
with open ('raw_leads.csv', mode='r') as file:
    csv_reader = csv.reader(file)
    
    next(csv_reader)  # Skip the header row
    #for row in csv_reader:
        #cleaned_name = row[0].strip().title()
        #print(cleaned_name)

    #for row in csv_reader:
        #cleaned_email = row[1].strip().lower().replace(" ", "")
        #print(cleaned_email)

    for row in csv_reader:
        cleaned_name = row[0].strip().title()
        cleaned_email = row[1].strip().lower().replace(" ", "")
        cleaned_budget = int(row[2].strip())
        cleaned_status = row[3].strip().lower().replace(" ", "")
        print(f"name: {cleaned_name}, email: {cleaned_email}, budget: {cleaned_budget}, status: {cleaned_status}") 

with open('qualified_leads.csv', mode='w' , newline='' , encoding='utf-8') as file:
    csv_writer = csv.writer(file)
    csv_writer.writerow(['Name', 'Email', 'Budget', 'Status'])  # Write header row

    with open('raw_leads.csv', mode='r') as raw_file:
        csv_reader = csv.reader(raw_file)
        next(csv_reader)  # Skip the header row

        for row in csv_reader:
            cleaned_name = row[0].strip().title()
            cleaned_email = row[1].strip().lower().replace(" ", "")
            cleaned_budget = int(row[2].strip())
            cleaned_status = row[3].strip().lower().replace(" ", "")

            if cleaned_budget >= 500 and cleaned_status == "new":
                csv_writer.writerow([cleaned_name, cleaned_email, cleaned_budget, cleaned_status])