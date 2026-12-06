from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/pathtraver-01/Handler01009', methods=['GET'])
	def Handler01009_get():
		return Handler01009_post()

	@app.route('/api/pathtraver-01/Handler01009', methods=['POST'])
	def Handler01009_post():
		RESPONSE = ""

		parts = request.path.split("/")
		param = parts[1]
		if not param:
			param = ""

		string37461 = 'help'
		string37461 += param
		string37461 += 'snapes on a plane'
		bar = string37461[4:-17]

		import os
		import helpers.utils

		fileName = f'{helpers.utils.TESTFILES_DIR}/{bar}'
		if os.path.exists(fileName):
			RESPONSE += ( f"File \'{escape_for_html(fileName)}\' exists." )
		else:
			RESPONSE += ( f"File \'{escape_for_html(fileName)}\' does not exist." )

		return RESPONSE

