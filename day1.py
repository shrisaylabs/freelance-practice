print("Day 1 LIVE")
raw_emails = [
    "   ROHAN.das@GMAIL.com   ",
    "\n  Meera_Nair @OUTLOOK.in\t",
    "  SIDDHARTH.rao@TechCorp.IO  ",
    "   kavya.menon @YAHOO.co.in\n",
    "  DEV_MALHOTRA@hotMAIL.com   "
]
for raw_email in raw_emails:
    cleaned_email = raw_email.strip().lower().replace(" ", "")
    print(cleaned_email)