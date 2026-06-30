#===========================================================
# APP NAME HERE
# By YOUR NAME HERE
#===========================================================

from flask import Flask, request, session, render_template, flash, redirect, send_file, make_response
from werkzeug.security import generate_password_hash, check_password_hash
from dotenv import load_dotenv
from os import getenv
from io import BytesIO
import html
from app.helpers import *


# Create the app
app = Flask(__name__)


#===========================================================
# App Routes Handlers
#===========================================================

#-----------------------------------------------------------
# Task list page - Show all the tasks
#-----------------------------------------------------------
@app.get("/")
def show_all_tasks():
    with connect_db() as db:
        sql = """
            SELECT id, complete, priority, name
            FROM tasks
            WHERE complete = 0
        """
        params = ()
        tasks = db.execute(sql, params).fetchall()

        sql = """
            SELECT id, complete, priority, name
            FROM tasks
            WHERE complete = 1
        """
        params = ()
        tasks_done = db.execute(sql, params).fetchall()

        return render_template("pages/tasks.jinja", tasks=tasks, tasks_done=tasks_done)


#-----------------------------------------------------------
# Task list page - Show all the tasks
#-----------------------------------------------------------
@app.post("/task/new")
def add_new_task():
    #get form data
    species = request.form.get("name", "unknown").strip()
    name = request.form.get("priorty", "unknown").strip()

    #connect to the DB
    with connect_db() as db:
        sql = """
            INSERT INTO tasks (name, priority)
            VALUES (?, ?)
        """

        params = (species, name)

        #run the query
        db.execute(sql, params)

        flash(f"task: {name} added successfully") 

        #Done back to the list
        return redirect("/tasks.jinja")
#-----------------------------------------------------------
# Task completion
#-----------------------------------------------------------
@app.get("/task/<int:id>/complete")
def complete_task():
    with connect_db() as db:

        params = ()
        tasks = db.execute(sql, params).fetchall()

        return render_template("pages/tasks.jinja", tasks=tasks)



#-----------------------------------------------------------
# Help page - Show some help
#-----------------------------------------------------------
@app.get("/help")
def show_help():

    flash("Flash test message")
    flash("Flash test message with a longer bit of text")
    flash("Success test message", "success")
    flash("Error test message", "error")

    return render_template("pages/help.jinja")


#===========================================================
# Configure the app
#===========================================================
load_dotenv()
app.config.from_prefixed_env()
init_logging(app)
init_text_filters(app)
init_date_filters(app)
init_error_handlers(app)
init_database()
register_commands(app)

