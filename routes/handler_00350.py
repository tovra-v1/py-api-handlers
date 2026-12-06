from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/cmdi-00/Handler00350', methods=['GET'])
	def Handler00350_get():
		return Handler00350_post()

	@app.route('/api/cmdi-00/Handler00350', methods=['POST'])
	def Handler00350_post():
		RESPONSE = ""

		import helpers.separate_request
		
		wrapped = helpers.separate_request.request_wrapper(request)
		param = wrapped.get_form_parameter("Handler00350")
		if not param:
			param = ""

		map11630 = {}
		map11630['keyA-11630'] = 'a-Value'
		map11630['keyB-11630'] = param
		map11630['keyC'] = 'another-Value'
		bar = "safe!"
		bar = map11630['keyB-11630']
		bar = map11630['keyA-11630']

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

