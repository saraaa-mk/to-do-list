from flask import Flask
from flask import render_template
from flask import request
from flask import redirect
from flask import url_for
app=Flask(__name__)
tasks=[{"id":1, "text": "Solve math tools for crypto", "done": False, "pinned": True }, {"id":2, "text": "Clean ur closet", "done": True, "pinned": False }]
@app.route('/')
def hello():
    return render_template("index.html", tasks=tasks)
@app.route('/task/<int:task_num>')
def task(task_num):
    return f"task {task_num}"
@app.route('/add', methods=['POST'])
def add_a_task():#we created a new list to collect the ids, then we got the text the user typed, stripped it from any whitespace
    #so if its empty were gonna redirect, then if list of ids empty l id twelli 1, else we check the max ids and add 1
    #we created a dict for the new task and appended it to the list of tasks
    ids=[]
    for task in tasks:
        ids.append(task["id"])
    task_text=request.form["task"]
    task_text=task_text.strip()
    if task_text=="":
        return redirect(url_for("hello"))
    task_id = max(ids) + 1 if ids else 1
    tasks.append({"id": task_id, "text": task_text, "done": False, "pinned": False })
    return redirect(url_for("hello"))
@app.route('/pin/<int:task_id>', methods=['POST'])
def pin_task(task_id):#the task when its pinned cant go up or down the list of tasks, lazem nssegemha
    for task in tasks:
        if task["id"] == task_id:
            task["pinned"] = not task["pinned"]
            break
    return redirect(url_for("hello"))
@app.route('/done/<int:task_id>', methods=['POST'])
def done_task(task_id):
    for task in tasks:
        if task["id"] == task_id:
            task["done"] = not task["done"]
            break
    return redirect(url_for("hello"))
@app.route('/delete/<int:task_id>', methods=['POST'])
def delete_task(task_id):
    global tasks #means were using hadik task variable li f lfo9
    tasks = [task for task in tasks if task["id"] != task_id] #its like were creating a new list that has every item mn ghir the one that i requested its id

    return redirect(url_for("hello"))
    
