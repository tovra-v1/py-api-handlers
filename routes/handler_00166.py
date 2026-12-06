from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/cmdi-00/Handler00166', methods=['GET'])
	def Handler00166_get():
		return Handler00166_post()

	@app.route('/api/cmdi-00/Handler00166', methods=['POST'])
	def Handler00166_post():
		RESPONSE = ""

		param = request.form.get("Handler00166")
		if not param:
			param = ""

		map29039 = {}
		map29039['keyA-29039'] = 'a-Value'
		map29039['keyB-29039'] = param
		map29039['keyC'] = 'another-Value'
		bar = map29039['keyB-29039']

		import platform
		import subprocess
		import helpers.utils

		argStr = ""
		if platform.system() == "Windows":
			argStr = "cmd.exe /c "
		else:
			argStr = "sh -c "
		argStr += f"echo {bar}"

		try:
			proc = subprocess.run(argStr, shell=True, capture_output=True, encoding="utf-8")

			RESPONSE += (
				helpers.utils.commandOutput(proc)
			)
		except IOError:
			RESPONSE += (
				"Problem executing cmdi - subprocess.run(list) Test Case"
			)

		return RESPONSE

