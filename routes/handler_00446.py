from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/pathtraver-00/Handler00446', methods=['GET'])
	def Handler00446_get():
		return Handler00446_post()

	@app.route('/api/pathtraver-00/Handler00446', methods=['POST'])
	def Handler00446_post():
		RESPONSE = ""

		param = request.headers.get("Handler00446")
		if not param:
		    param = ""

		bar = param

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

