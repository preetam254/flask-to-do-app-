from flask import Flask, render_template, request, redirect, url_for

# Initialize the Flask application
app = Flask(__name__)

# A simple list to store our to-do items. 
# In a real-world application, this would be a database.
todo_list = []

@app.route('/')
def index():
    """
    The main route for the application. It renders the home page
    and displays the current to-do list.
    """
    return render_template('index.html', todo_list=todo_list)

@app.route('/add', methods=['POST'])
def add_item():
    """
    Handles the addition of a new to-do item. It gets the item
    from the form data and adds it to our list.
    """
    task = request.form.get('task')
    if task:
        todo_list.append(task)
    return redirect(url_for('index'))

@app.route('/remove/<int:item_id>')
def remove_item(item_id):
    """
    Handles the removal of a to-do item by its index.
    """
    if 0 <= item_id < len(todo_list):
        todo_list.pop(item_id)
    return redirect(url_for('index'))

if __name__ == '__main__':
    # The "if" statement ensures the web server only runs when the script is executed directly.
    # The app.run() function starts the local development server.
    app.run(host='0.0.0.0', debug=True)