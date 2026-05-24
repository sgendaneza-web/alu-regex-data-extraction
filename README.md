*What this program about*

This program reads a raw text file that simulates 
and extracts four types of data using regex patterns:
- Email addresses (including ALU-specific validation)
- Credit card numbers
- URLs
- Hashtags

*How to run it*
1. Open your terminal and navigate to the project folder
2. Run this command:
py src/main.py
3. Results will print to the terminal and save to `output/sample-output.json`

*Regex Patterns Explained*
 #Emails
 ALU Staff Email:`[a-zA-Z0-9._%+-]+@alueducation\.com` (Only valid ALU staff addresses)
 ALU Alumni Email: `[a-zA-Z0-9._%+-]+@alumni\.alueducation\.com` (Only valid alumni addresses)
 ALU SI Email: `[a-zA-Z0-9._%+-]+@si\.alueducation\.com` (Only valid SI addresses)
 General Email: `[a-zA-Z0-9][a-zA-Z0-9._%+-]*@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}` (Any valid email)

 Credit Card: `\d{4} \d{4} \d{4} \d{4}\|\d{4} \d{6} \d{5}` (Visa/Mastercard and Amex)

 URL:  `https?://[a-zA-Z0-9.-]+[/\w.,%?=&@:;#~+\-]*` (http and https only)

 Hashtag: `#[a-zA-Z0-9][a-zA-Z0-9_]*` (Must start with letter or digit)

*Security Measures*
- Emails must start with a letter or digit — rejects malformed addresses
- `javascript:` and bare `http://` URLs are ignored by the pattern
- Suspicious URLs are flagged with a warning
- Credit card numbers are masked in output — only last group visible
- SQL injection and XSS attempts are never treated as valid data
