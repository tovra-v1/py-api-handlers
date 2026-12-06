from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/cmdi-00/Handler00736', methods=['GET'])
	def Handler00736_get():
		return Handler00736_post()

	@app.route('/api/cmdi-00/Handler00736', methods=['POST'])
	def Handler00736_post():
		RESPONSE = ""

		param = request.args.get("Handler00736")
		if not param:
			param = ""

		map81232 = {}
		map81232['keyA-81232'] = 'a-Value'
		map81232['keyB-81232'] = param
		map81232['keyC'] = 'another-Value'
		bar = "safe!"
		bar = map81232['keyB-81232']
		bar = map81232['keyA-81232']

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

