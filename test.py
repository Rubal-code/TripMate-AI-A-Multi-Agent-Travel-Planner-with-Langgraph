print("Starting test...")

from tools.tavily_tool import tavily_search
from tools.flight_tool import search_flights
from backend import run_travel_agent
from dotenv import load_dotenv

load_dotenv()

# print("Tavily function imported")

# result = tavily_search("best hotels in india")

# print("Result received:")
# print(result)

# res=search_flights("make a trip to canada")
# print(res)  


user_input = input("enter travel request:")
response=run_travel_agent(
    user_input=user_input,
    thread_id="test_user"
)
print("\n FINAL RESPONSE \n")
print(response['answer'])

