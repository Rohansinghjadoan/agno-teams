from agno.agent import Agent
from agno.team import Team
from agno.models.google import Gemini
from agno.db.sqlite import SqliteDb
from agno.tools.duckduckgo import DuckDuckGoTools
from dotenv import load_dotenv

load_dotenv()
db=SqliteDb(db_file='team_db/demo.db',
          session_table='session_table')

llm=Gemini(id="gemini-2.5-flash")

## build the team of agent that maintains 3 list in session state 

## session_state={geroceries:[],todo_list:[],study_list:[]}

def add_item(session_state:dict,list_name:str,item_name:str)->str:
    """add item to the specified list"""
    list_name=list_name.lower()
    item_name=item_name.lower()
    session_state[list_name].append(item_name)
    return f"the item {item_name} added to {list_name}"

def remove_item(session_state:dict,list_name:str,item_name:str)->str:
    """Remove items to the specified list"""
    list_name=list_name.lower()
    session_state[list_name].remove(item_name)
    return f"the item{item_name} removed from {list_name}"

def list_item(session_state:dict,list_name:str)->str:
    """list all the items from the list"""
    list_name=list_name.lower()
    text='\n'.join([f'-{item}'for item in session_state[list_name]])
    return f'The items in the {list_name} are {text}'

def clear_list(session_state:dict,list_name:str)->str:
    """cleare all the item form the list """
    list_name=list_name.lower()
    session_state[list_name].clear()
    return f'list : {list_name}cleared of all the items '

## make a agent with all of them 

grocery_agent=Agent(
    id='grocery_agent',
    name='Grocery Agent',
    role='Manages list of the item in the grocery list',
    instructions=["You are an expert in managing grocery lists",
                  'you can add or remove item from the list',
                  "you can also see the items in the list",
                  'you can clear the list of item is aksed to do so '],
    model=llm,
    tools=[add_item,remove_item,clear_list]
)
# define the todo list agent
todo_agent = Agent(
    id="todo_agent",
    name="ToDo Agent",
    role="Manages list of items in a To Do List",
    instructions=["You are an expert in managing Todo lists",
                  "you can add or remove item from the list",
                  "you can also see the items in the list",
                  "you can clear the list of items if asked to do so"],
    model=llm,
    tools=[add_item, remove_item, list_item, clear_list]
)


# define the study list agent
study_agent = Agent(
    id="study_agent",
    name="Study Agent",
    role="Manages list of items in a Study List",
    instructions=["You are an expert in managing Study lists",
                  "you can add or remove item from the list",
                  "you can also see the items in the list",
                  "you can clear the list of items if asked to do so"],
    model=llm,
    tools=[add_item, remove_item, list_item, clear_list]
)

list_manager=Team(
    name='personal List Manager',
    db=db,
    
    members=[grocery_agent, todo_agent, study_agent],
    role="You ar an expert team leader that manages sub agents with great accuracy",
    instructions=["You are an expert in managing different types of personal lists",
                  "The lists are: groceries_list, study_list, todo_list",
                  "The groceries_list is {groceries_list}",
                  "The todo list is {todo_list}",
                  "The study list is {study_list}",
                  "Make sure to use the list names as mentioned",
                  "your task is to manage these three lists where you can add, remove, list down items or clear any specified list",
                  "decide the name of the list based on user query",
                  "tasks will be handled by the members, you just delegate what to do"],
    model=llm,
    stream=True,
    markdown=True,
    session_state={"groceries_list":[], "todo_list":[], "study_list":[]},
    add_session_state_to_context=True,
    add_history_to_context=True,
    num_history_runs=3
)

    

list_manager.cli_app(stream=True, markdown=True)