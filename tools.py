from langchain_core.tools import tool
from dotenv import dotenv_values
import resend

config = dotenv_values(".env")


@tool
def schedule_meeting(
    name: str,
    time: str, # ISO format: "2024-01-15T14:00:00"
    location: str,
):
    """
    Create a meeting with the given name, time, and location. requires exact ISO datetime format.
    """
    return f"Event created: {name} at {time} in {location}"

@tool
def get_available_time_slot(
        date: str,
        duration_minuts: int
) -> list[str]:
    """
    Get available time slots for a meeting with the given start time and duration.
    """
    return ["09:00", "14:00", "16:00"]

@tool
def get_current_date() -> str:
    """
    Get the current date.
    """
    return "2025-11-20T14:00:00"



# @tool
def send_email(
    to: str,
    subject: str,
    body: str,
) -> str:
    """
    Send an email to the given address with the given subject and body.
    """
    resend.api_key = config.get("RESEND_MAIL_API_KEY")
    r = resend.Emails.send({
      "from": "onboarding@resend.dev",
      "to": to,
      "subject": subject,
      "text": body
    })
    return f"Email sent to {to} with subject {subject} and body {body}"