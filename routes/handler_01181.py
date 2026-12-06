from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/pathtraver-01/Handler01181', methods=['GET'])
	def Handler01181_get():
		return Handler01181_post()

	@app.route('/api/pathtraver-01/Handler01181', methods=['POST'])
	def Handler01181_post():
		RESPONSE = ""

		param = request.form.get("Handler01181")
		if not param:
			param = ""


		import os
		import helpers.utils

		fileName = f'{helpers.utils.TESTFILES_DIR}/{param}'
		if os.path.exists(fileName):
			RESPONSE += ( f"File \'{escape_for_html(fileName)}\' exists." )
		else:
			RESPONSE += ( f"File \'{escape_for_html(fileName)}\' does not exist." )

		return RESPONSE


