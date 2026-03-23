from flask import Blueprint

bp_main = Blueprint('name', __name__)
@bp_main.route("/")
@bp_main.route("/index")

def index():
    user = {'usernmae': 'Gui'}
    print("")
    return f'''
    <html> 
        <head> 
            <title>
                Home Page - Delivery UVV
            <title>
        <head> 
        <body>
            <h1>Ola {user['username']}<h1>
        <body>
        
    '''