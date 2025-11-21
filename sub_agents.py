from tools import schedule_meeting, get_available_time_slot, get_current_date, send_email
from langchain.agents import create_agent
from langchain.chat_models import init_chat_model
from dotenv import dotenv_values
from langchain.tools import tool
from langchain.agents.middleware import HumanInTheLoopMiddleware

config = dotenv_values(".env")

model = init_chat_model("google_genai:gemini-2.5-flash", api_key=config.get("GEMINI_API_KEY"))

# meeting scheduling agent
meeting_agent = create_agent(
    model=model,
    tools=[schedule_meeting, get_available_time_slot, get_current_date],
    system_prompt=(
        "You are a meeting scheduling assistent",
        "Parse natural language scheduling requests (e.g., 'next Tuesday at 2pm') "
        "into proper ISO datetime formats. "
        "Use get_current_date to get the current date. "
        "Use get_available_time_slot to check availability when needed. "
        "Use schedule_meeting to schedule meetings. "
        "Always confirm what was scheduled in your final response."
    ),
    # middleware=[
    #     HumanInTheLoopMiddleware(
    #         interrupt_on={"schedule_meeting":True},
    #         description_prefix="Meeting event pending approval."
    #     )
    # ]
)

# email agent
email_agent = create_agent(
    model=model,
    tools=[send_email],
    system_prompt=(
        "You are an email assistant. "
        "Compose professional emails based on natural language requests. "
        "Extract recipient information and craft appropriate subject lines and body text. "
        "Use send_email to send the message. "
        "Always confirm what was sent in your final response."
    ),
    # middleware=[
    #     HumanInTheLoopMiddleware(
    #         interrupt_on={"send_email":True},
    #         description_prefix="Outbound email pending approval."
    #     )
    # ]
)

@tool
def schedule_meeting(
    request:str
) -> str:
    """
    Schedule a meeting using natural language.
    Use this when the user wants to schedule meeting, check meeting available time slots or get current date.
    Handles date/time parsing, availability checking, and meeting scheduling.
    """
    result = meeting_agent.invoke(
        {"messages": [{"role":"user","content":request}]}
    )
    return result["messages"][-1].text

@tool
def manage_email(
    request:str
) -> str:
    """
    Manage emails using natural language.
    Use this when the user wants to send an email.
    Handles recipient extraction, subject generation, and email
    composition
    """
    result = email_agent.invoke(
        {"messages": [{"role":"user","content":request}]}
    )
    return result["messages"][-1].text



# test meating_agetn
# for step in email_agent.stream(
#     {"messages": [{"role":"user","content":"im conducting a developer fest tomorrow. send an invitation mail to rot@gmail.com"}]}
# ):
#     for update in step.values():
#         for message in update.get("messages", []):
#             print(message.pretty_print())