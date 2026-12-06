from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/cmdi-00/Handler00431', methods=['GET'])
	def Handler00431_get():
		return Handler00431_post()

	@app.route('/api/cmdi-00/Handler00431', methods=['POST'])
	def Handler00431_post():
		RESPONSE = ""

		param = ""
		for name in request.form.keys():
			if "Handler00431" in request.form.getlist(name):
				param = name
				break

		bar = param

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

