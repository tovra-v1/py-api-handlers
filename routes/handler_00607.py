from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/cmdi-00/Handler00607', methods=['GET'])
	def Handler00607_get():
		return Handler00607_post()

	@app.route('/api/cmdi-00/Handler00607', methods=['POST'])
	def Handler00607_post():
		RESPONSE = ""

		param = ""
		headers = request.headers.getlist("Handler00607")
		
		if headers:
			param = headers[0]

		string50110 = 'help'
		string50110 += param
		string50110 += 'snapes on a plane'
		bar = string50110[4:-17]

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

