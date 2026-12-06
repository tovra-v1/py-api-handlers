from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/pathtraver-00/Handler00089', methods=['GET'])
	def Handler00089_get():
		return Handler00089_post()

	@app.route('/api/pathtraver-00/Handler00089', methods=['POST'])
	def Handler00089_post():
		RESPONSE = ""

		param = request.form.get("Handler00089")
		if not param:
			param = ""

		map83150 = {}
		map83150['keyA-83150'] = 'a-Value'
		map83150['keyB-83150'] = param
		map83150['keyC'] = 'another-Value'
		bar = map83150['keyB-83150']

		import pathlib
		import helpers.utils

		static_files = pathlib.Path(helpers.utils.TESTFILES_DIR)
		p = static_files / bar
		if p.exists():
			RESPONSE += ( f"File \'{escape_for_html(str(p))}\' exists." )
		else:
			RESPONSE += ( f"File \'{escape_for_html(str(p))}\' does not exist." )

		return RESPONSE

