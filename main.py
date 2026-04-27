import csv

file_path = 'data/country.csv'

with open(file_path, encoding='utf-8') as f:
    csv_reader = csv.reader(f, delimiter=',')
    
    
    # next(csv_reader) # Skip the first line (headers) and goes to next line, if you want to skip the headers and only print the data, uncomment this line
    next(csv_reader) 
     
    
    
    
    # Basic printing of all rows / get access to the headers
    for line in csv_reader:
        print(line)
        
    # # Accessing specific columns by index/ get access to the headers
    # for line_no, line in enumerate(csv_reader, 1):
    #     # If line 1 print separate as headers and data, else print as data
    #     if line_no == 1:
    #         print("Headers:")
    #         print(line)
    #         print("Data:")
    #     else: # For all other lines, print as darn line
    #         print(line)
    
    
    
    
    with open(file_path,encoding='utf-8') as f:
        csv_reader = csv.DictReader(f, delimiter=',')
        
        next(csv_reader)
        
        for line in csv_reader:
            # print(f"The area of {dict['name']} is {dict['area']} km²")
            print(dict)
    customer_header = ['country Name' , 'Area' , 'Code2' , 'Code3' ]
    
    with open(file_path, encoding='utf-8') as f:
        csv_reader = csv.DictReader(f, field_names)  # fieldnames=customer_header
        for dict in csv_reader:
            print(dict) 