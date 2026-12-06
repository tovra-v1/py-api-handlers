from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/cmdi-00/Handler00900', methods=['GET'])
	def Handler00900_get():
		return Handler00900_post()

	@app.route('/api/cmdi-00/Handler00900', methods=['POST'])
	def Handler00900_post():
		RESPONSE = ""

		import helpers.separate_request
		
		wrapped = helpers.separate_request.request_wrapper(request)
		param = wrapped.get_query_parameter("Handler00900")
		if not param:
			param = ""

		import configparser
		
		bar = 'safe!'
		conf10363 = configparser.ConfigParser()
		conf10363.add_section('section10363')
		conf10363.set('section10363', 'keyA-10363', 'a_Value')
		conf10363.set('section10363', 'keyB-10363', param)
		bar = conf10363.get('section10363', 'keyA-10363')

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

