from langchain_core.tools import tool
from api.myemailer.sender import send_mail
from api.myemailer.inbox_reader import read_inbox
from api.ai.services import generate_email_message

@tool
def send_me_email(subject:str, content:str) -> str:
    """
    Send an email to myself with subject and content.

    Arguments:
    - subject: str - Text subject of email
    - Content: str - Text body content of the email
    """
    try:
        send_mail(subject=subject, content=content)
    except:
        return "Not sent"
    return "Sent Email" 

@tool
def get_unread_emails(hours_ago:int = 24) -> str:
    """
    Read all emails from my inbox within the last N hours

    Arguments:
    - hours_ago: int = 24 - Number of hours ago to retrieve in the inbox 

    Returns:
    A string of emails seperated by a line "----"
    """
    try: 
        emails = read_inbox(hours_ago=hours_ago, verbose=False)
    except:
        return "Error getting emails"
    cleaned=[]
    for email in emails:
        print(email)
        data = email.copy()
        if "html_body" in data:
            data.pop('html_body')
        msg = ""
        for k,v in data.items():
            msg += f"{k}:\t{v}"
        cleaned.append(msg)
    return "\n-----\n".join(cleaned) 

@tool
def research_email(query:str):
    """
    Perform Research based on a query
    
    Arguments:
    - query:str - Topic of Research
    """
    response = generate_email_message(query)
    msg = f"Subject {response.subject}\nBody: {response.contents}"
    return msg