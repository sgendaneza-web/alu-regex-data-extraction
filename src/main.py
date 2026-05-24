import re
import json

# I'll need to first tell our python file to read the raw text.txt file I put in the input folder.
with open("input/raw-text.txt", "r", encoding="utf-8") as f:
    raw_text= f.read()
# I need to verify if it has been read
print("Input loaded successfully.")

# Now, let's start from the emails and add the patterns we'll be looking for.
#We'll start with the ALU emails. 
alu_staff_pattern   = r'[a-zA-Z0-9._%+-]+@alueducation\.com'
alu_alumni_pattern  = r'[a-zA-Z0-9._%+-]+@alumni\.alueducation\.com'
alu_si_pattern      = r'[a-zA-Z0-9._%+-]+@si\.alueducation\.com'

#There should be a a general pattern that will not only catch the ALU emails, but also the catch other emails that have gmail or yahoo.com
general_pattern =  r'[a-zA-Z0-9][a-zA-Z0-9._%+-]*@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'

#We need to find the patterns now in the text, but we should remember to add a set() function to remove duplicates
alu_staff_emails  = list(set(re.findall(alu_staff_pattern, raw_text)))
alu_alumni_emails = list(set(re.findall(alu_alumni_pattern, raw_text)))
alu_si_emails     = list(set(re.findall(alu_si_pattern, raw_text)))
all_emails        = list(set(re.findall(general_pattern, raw_text)))

#Now, we need to list them now
print("ALU Staff Emails:", alu_staff_emails)
print("ALU Alumni Emails:", alu_alumni_emails)
print("ALU SI Emails:", alu_si_emails)
print("All Emails Found:", all_emails)

#Let's continue with checking for credit cards
# There are two types of credit cards visa and mastercard
# Visa credit cards begin with four digits space, four digits space, four digits space, and other four digits and space.
# For mastercard credit cards, they begin with four digits space, six digitsspace, and five digits space.
# Now let's create the pattern
credit_card_pattern = r'\d{4} \d{4} \d{4} \d{4}|\d{4} \d{6} \d{5}'

# Let's find the credit numbers now
credit_cards = list(set(re.findall(credit_card_pattern, raw_text)))

#Now, I need to secure the credit card numbers only the last four digits should be visible.
#This is where mask card() function comes in

def mask_card(card):
    parts = card.split(" ")
    masked = " ".join(["****"] * (len(parts) - 1) + [parts[-1]])
    return masked

masked_cards = [mask_card(card) for card in credit_cards]

print("\nCredit Cards Found (masked for security):")
for card in masked_cards:
    print(" ", card)

#Let's continue with finding the URLs
#We'll need to first write the pattern we need to search for
url_pattern = r'https?://[a-zA-Z0-9.-]+[/\w.,%?=&@:;#~+\-]*'

#Find the matches and remove duplicates
urls = list(set(re.findall(url_pattern, raw_text)))

#We need to flag malicious urls
suspicious_keywords = ['phishing', 'malware', 'hack', 'free-money', 'win-prize']
print("\nURLs Found:")
for url in urls:
    # Check if URL contains suspicious keywords
    if any(keyword in url.lower() for keyword in suspicious_keywords):
        print(f"  SUSPICIOUS: {url}")
    else:
        print(f"  {url}")

#Now let's do a hashtag extraction
#We need to write a pattern we'll go with
hashtag_pattern = r'#[a-zA-Z0-9][a-zA-Z0-9_]*'

#Let's find the hashtags
hashtags = list(set(re.findall(hashtag_pattern, raw_text)))

print("\nHashtags Found:")
for hashtag in hashtags:
    print(f"  {hashtag}")

# Now, Let's save the output in the json file
results = {
    "emails": {
        "alu_staff": alu_staff_emails,
        "alu_alumni": alu_alumni_emails,
        "alu_si": alu_si_emails,
        "all_emails": all_emails
    },
    "credit_cards": {
        "note": "Full card numbers are masked for security",
        "found": masked_cards
    },
    "urls": {
        "clean": [url for url in urls if not any(k in url.lower() for k in suspicious_keywords)],
        "suspicious": [url for url in urls if any(k in url.lower() for k in suspicious_keywords)]
    },
    "hashtags": hashtags
}

with open("output/sample-output.json", "w", encoding="utf-8") as f:
    json.dump(results, f, indent=4)

print("\nResults saved to output/sample-output.json ")

