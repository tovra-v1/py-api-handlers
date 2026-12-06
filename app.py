import os
import importlib

from flask import (Flask, redirect, request, render_template, send_from_directory)

app = Flask(__name__)

app.secret_key = b'if you need this you are doing something wrong'

test_files = [f'routes.{file}' for file in filter(lambda str: str.startswith('handler_'), os.listdir('routes'))]

for test in test_files:
	if not test.endswith('__.py') and test.endswith('.py'):
		testmod = importlib.import_module(test[:-len('.py')])
		testmod.init(app)



@app.route('/api/<path:mypath>')
def show_page(mypath: str):
	if mypath.endswith(".html") and not mypath.endswith("404.html"):
		return render_template(f"web/{mypath}")
	else:
		return send_from_directory(os.path.join(app.root_path, 'templates'), mypath)

@app.route('/')
def default_page():
	return redirect("portal/Index.html")

@app.route('/redirected')
def redirected():
	return 'you\'ve been pwned'

if __name__ == '__main__':
	app.run()
