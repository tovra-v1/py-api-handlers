from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/pathtraver-00/Handler00523', methods=['GET'])
	def Handler00523_get():
		return Handler00523_post()

	@app.route('/api/pathtraver-00/Handler00523', methods=['POST'])
	def Handler00523_post():
		RESPONSE = ""

		param = ""
		headers = request.headers.getlist("Handler00523")
		
		if headers:
			param = headers[0]

		bar = param

		import pathlib
		import helpers.utils

		static_files = pathlib.Path(helpers.utils.TESTFILES_DIR)
		p = static_files / bar
		if p.exists():
			RESPONSE += ( f"File \'{escape_for_html(str(p))}\' exists." )
		else:
			RESPONSE += ( f"File \'{escape_for_html(str(p))}\' does not exist." )

		return RESPONSE

