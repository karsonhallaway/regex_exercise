import re

records = [
    "Name: Alice Johnson | Email: alice.j@gmail.com | Phone: (555) 123-4567 | Joined: 01/15/2023",
    "Name: Bob Smith | Email: bob_smith@yahoo.com | Phone: 555.987.6543 | Joined: 03-22-2023",
    "Name: Charlie Brown | Email: charlie@outlook.com | Phone: 555 111 2222 | Joined: 2023/07/01",
    "Name: Diana Prince | Email: diana.prince@company.co.uk | Phone: (555)444-3333 | Joined: 11/30/2023",
]

# Tasks: write python functions using re   

def extract_names(records): 
    """Extract names from the list of records."""
    names = []
    for record in records:
        match = re.search(r"Name: (.*?) \|", record)
        if match:
            names.append(match.group(1))
    return names

# extract_emails(records) - Return a list of email addresses
def extract_emails(records):
    emails = []
    for record in records:
        match = re.search(r"Email: (.*?) \|", record)
        if match: 
            emails.append(match.group(1))
    return emails

# normalize_phones(records) - Return all phone numbers in XXX-XXX-XXXX format
def normalize_phones(records):
    clean_phone_numbers = []
    for record in records:
        match = re.search(r"Phone: (.*?) \|", record)
        if match:
            phone = match.group(1)
            phone = re.sub(r"\D", "", phone)
            if len(phone) == 10:
                phone = f"{phone[:3]}-{phone[3:6]}-{phone[6:]}"
            clean_phone_numbers.append(phone)
    return clean_phone_numbers
    

# extract_dates(records) - Return all dates, regardless of format
def extract_dates(records): 
    dates = [] 
    for record in records: 
        match = re.search(r"Joined: (.*?)$", record) 
        if match: 
            dates.append(match.group(1)) 
    return dates

# Write a function that parses each record into a dictionary: {"name":...,"email":..., "phone":..., "joined":...}
def parse_records(records): 
    parsed_records = [] 
    for record in records: 
        name_match = re.search(r"Name: (.*?) \|", record) 
        email_match = re.search(r"Email: (.*?) \|", record) 
        phone_match = re.search(r"Phone: (.*?) \|", record)
        joined_match = re.search(r"Joined: (.*?)$", record)
        if name_match and email_match and phone_match and joined_match:
            parsed_records.append({
                "name": name_match.group(1),
                "email": email_match.group(1),
                "phone": phone_match.group(1),
                "joined": joined_match.group(1)
            })
    return parsed_records 


# Test Prints:
print(extract_names(records)) 
print(extract_emails(records))
print(normalize_phones(records))
print(extract_dates(records))
print(parse_records(records))
