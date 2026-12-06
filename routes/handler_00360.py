from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/pathtraver-00/Handler00360', methods=['GET'])
	def Handler00360_get():
		return Handler00360_post()

	@app.route('/api/pathtraver-00/Handler00360', methods=['POST'])
	def Handler00360_post():
		RESPONSE = ""

		param = ""
		for name in request.form.keys():
			if "Handler00360" in request.form.getlist(name):
				param = name
				break

		num = 106
		
		bar = "This_should_always_happen" if 7 * 18 + num > 200 else param

		import pathlib
		import helpers.utils

		static_files = pathlib.Path(helpers.utils.TESTFILES_DIR)
		p = static_files / bar
		if p.exists():
			RESPONSE += ( f"File \'{escape_for_html(str(p))}\' exists." )
		else:
			RESPONSE += ( f"File \'{escape_for_html(str(p))}\' does not exist." )

		return RESPONSE

