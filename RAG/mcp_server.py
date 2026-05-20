from fastapi import FastAPI
import google.generativeai as genai
import json
import sqlite3

app = FastAPI()

genai.configure(api_key="AIzaSyD7TM-h8iukt9oBCOWzOTdpmh7OllY9Zts")

model=genai.GenerativeModel("gemini-flash-lite-latest")

conn = sqlite3.connect("company.db", check_same_thread=False)

cursor = conn.cursor()

# cursor.execute("""
# create table employees(
#                id INTEGER PRIMARY KEY AUTOINCREMENT,
#                name TEXT,
#                role TEXT,
#                department TEXT,
#                age INTEGER,
#                salary INTEGER,
#                skills TEXT
#                )""")

# cursor.execute("select count(*) from employees")
# count=cursor.fetchone()[0]
# if count ==0:
    # employees=[
    #     (
    #         "renu",
    #         "developer",
    #         "engineering",
    #         21,
    #         2000,
    #         "python"
    #                 ),
    #                 (
    #         "nagma",
    #         "PA",
    #         "engineering",
    #         21,
    #         4000,
    #         "People management"
    #                 ),(
    #         "nikitha",
    #         "manager",
    #         "MBA",
    #         21,
    #         2000,
    #         "AI"
    #                 ),(
    #         "sandhiya",
    #         "tester",
    #         "testing",
    #         21,
    #         4000,
    #         "java"
    #                 ),

    # ]

    # cursor.executemany("""
    # insert into employees(name, role, department, age, salary, skills) values(?,?,?,?,?,?) 
    # """, employees)

    # conn.commit()

# cursor.execute("select * from employees")
# print(cursor.fetchall())

def count_emp(department):
    query="select count(*) from employees where department like ?"
    cursor.execute(query,(f"%{department}%",))
    count = cursor.fetchone()[0]
    return{
        "count":count,
        "department":department
    }

def high_salary(role):
    query ="select * from employees where role like ? order by salary DESC limit 1"
    cursor.execute(query,(f"%{role}%",))
    return  cursor.fetchone()

def search(filter):
    query="select * from employees where 1=1 "
    values=[]
    if filter.get("role"):
        query+="AND  role like ?"
        values.append(f"%{filter['role']}%")
    if filter.get("department"):
        query+= "AND department like ?"
        values.append(f"%{filter['department']}%")
    if filter.get("age"):
        query+= "AND age > ?"
        values.append(f"%{filter['age']}%")
    if filter.get("skill"):
        query+= "AND skill like ?"
        values.append(f"%{filter['skill']}%")
    
    cursor.execute(query,values)
    output = cursor.fetchall()
    return output


@app.post("/query")
def  chat(msg:str):
    prompt=f"""
     your are an AI tool router:
     user message: "{msg}"

     Available Tools:
     1. search
     2.high_salary
     3.count_emp

     examples:
     {{
     "tool" : "search"
     "filters":{{
     "role":"Developer",
     "department":"Engineering",
     "age":30,
     "skill":"react"     
     }}
     }}

     {{
     "tool":"high_salary"
     "role":"developer"
     }}

     {{
     "tool" :"count_emp",
     "department":"HR"
     }}

     if no tool needed:
     {{
     "tool":"none"
    
     }}
     return only valid json :
"""

    llm_model = model.generate_content(prompt)
    decision = json.loads(llm_model.text)
    print(decision)

    if decision['tool'] == "high_salary":
        data = high_salary(decision["role"])
        answer_prompt = f"""
        user question:{msg}
        result: {data}
        give concise response
        """
        llm = model.generate_content(answer_prompt)
        return{
            "tool used":"highest salary",
            "reply": llm.text
        }
        
    if decision['tool'] == "count_emp":
        data = count_emp(decision["department"])
        answer_prompt = f"""
        user question:{msg}
        result: {data}
        give concise response
        """
        llm = model.generate_content(answer_prompt)
        return{
            "tool used":"count employee",
            "reply": llm.text
        }
    if decision['tool'] == "search":
        data = search(decision["filters"])
        answer_prompt = f"""
        user question:{msg}
        result: {data}
        give concise response
        """
        llm = model.generate_content(answer_prompt)
        return{
            "tool used":"searched  employee",
            "reply": llm.text
        }

@app.post("/chat")
def llm(msg:str):
    prompt=f"""
    You are a sql generator. Take user input and give sql query only.
    employees table
               id INTEGER PRIMARY KEY AUTOINCREMENT,
               name TEXT,
               role TEXT,
               department TEXT,
               age INTEGER,
               salary INTEGER,
               skills TEXT
               
    user input:{msg}
    """
    sql = model.generate_content(prompt)
    print(sql.text)
    
    try:
        cursor.execute(sql.text)
        rows = cursor.fetchall()

        answer_prompt = f"""
        user question:{msg}
        result: {rows}
        give concise response
        """
        llm = model.generate_content(answer_prompt)
        return{
            "reply": llm.text
        }
    except Exception as e:
        print(e)










# output = high_salary("tester")
# print(output)