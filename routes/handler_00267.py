from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/cmdi-00/Handler00267', methods=['GET'])
	def Handler00267_get():
		return Handler00267_post()

	@app.route('/api/cmdi-00/Handler00267', methods=['POST'])
	def Handler00267_post():
		RESPONSE = ""

		values = request.form.getlist("Handler00267")
		param = ""
		if values:
			param = values[0]

		map12501 = {}
		map12501['keyA-12501'] = 'a-Value'
		map12501['keyB-12501'] = param
		map12501['keyC'] = 'another-Value'
		bar = map12501['keyB-12501']

		import os
		import subprocess
		import helpers.utils

		argList = []
		if "Windows" in os.name:
			argList.append("cmd.exe")
			argList.append("-c")
		else:
			argList.append("sh")
			argList.append("-c")
		argList.append(f"echo {bar}")

		proc = subprocess.run(argList, capture_output=True, encoding="utf-8")
		RESPONSE += (
			helpers.utils.commandOutput(proc)
		)

		return RESPONSE

