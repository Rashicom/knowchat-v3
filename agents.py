from langchain.agents import create_agent
from dotenv import dotenv_values
from langchain.chat_models import init_chat_model
from sub_agents import schedule_meeting, manage_email
from langgraph.checkpoint.memory import InMemorySaver

config = dotenv_values(".env")

model = init_chat_model("google_genai:gemini-2.5-flash", api_key=config.get("GEMINI_API_KEY"))


# supervisor agent
supervisor_agent = create_agent(
    model=model,
    tools=[schedule_meeting, manage_email],
    system_prompt=(
        "You are a helpful personal assistant. "
        "You can schedule calendar events and send emails. "
    ),
    checkpointer=InMemorySaver(),
)


# # test meating_agent
# config = {"configurable": {"thread_id": "6"}}

# for step in supervisor_agent.stream(
#     {"messages": [{"role":"user","content":"send an developer fest invitation mail to rot@gmail.com. after that schedule a meeting for the same tommorow at 3pm in the conference room"}]},
#     config
# ):
#     for update in step.values():
#         print(">>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>    <<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<")
#         print(update)