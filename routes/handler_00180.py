from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/pathtraver-00/Handler00180', methods=['GET'])
	def Handler00180_get():
		return Handler00180_post()

	@app.route('/api/pathtraver-00/Handler00180', methods=['POST'])
	def Handler00180_post():
		RESPONSE = ""

		values = request.form.getlist("Handler00180")
		param = ""
		if values:
			param = values[0]

		string84140 = 'help'
		string84140 += param
		string84140 += 'snapes on a plane'
		bar = string84140[4:-17]

		import pathlib
		import helpers.utils

		static_files = pathlib.Path(helpers.utils.TESTFILES_DIR)
		p = static_files / bar
		if p.exists():
			RESPONSE += ( f"File \'{escape_for_html(str(p))}\' exists." )
		else:
			RESPONSE += ( f"File \'{escape_for_html(str(p))}\' does not exist." )

		return RESPONSE

