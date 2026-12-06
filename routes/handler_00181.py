from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/pathtraver-00/Handler00181', methods=['GET'])
	def Handler00181_get():
		return Handler00181_post()

	@app.route('/api/pathtraver-00/Handler00181', methods=['POST'])
	def Handler00181_post():
		RESPONSE = ""

		values = request.form.getlist("Handler00181")
		param = ""
		if values:
			param = values[0]

		possible = "ABC"
		guess = possible[1]
		
		match guess:
			case 'A':
				bar = param
			case 'B':
				bar = 'bob'
			case 'C' | 'D':
				bar = param
			case _:
				bar = 'bob\'s your uncle'

		import pathlib
		import helpers.utils

		static_files = pathlib.Path(helpers.utils.TESTFILES_DIR)
		p = (static_files / bar).resolve()

		if not str(p).startswith(str(static_files)):
			RESPONSE += (
				"Invalid Path."
			)
			return RESPONSE
		
		if p.exists():
			RESPONSE += ( f"File \'{escape_for_html(str(p))}\' exists." )
		else:
			RESPONSE += ( f"File \'{escape_for_html(str(p))}\' does not exist." )

		return RESPONSE

