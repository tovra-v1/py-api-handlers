from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/pathtraver-00/Handler00445', methods=['GET'])
	def Handler00445_get():
		return Handler00445_post()

	@app.route('/api/pathtraver-00/Handler00445', methods=['POST'])
	def Handler00445_post():
		RESPONSE = ""

		param = request.headers.get("Handler00445")
		if not param:
		    param = ""

		num = 106
		
		bar = "This should never happen" if (7*42) - num > 200 else param

		import pathlib
		import helpers.utils

		static_files = pathlib.Path(helpers.utils.TESTFILES_DIR)
		p = static_files / bar
		if p.exists():
			RESPONSE += ( f"File \'{escape_for_html(str(p))}\' exists." )
		else:
			RESPONSE += ( f"File \'{escape_for_html(str(p))}\' does not exist." )

		return RESPONSE

