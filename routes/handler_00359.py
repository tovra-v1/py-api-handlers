from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/pathtraver-00/Handler00359', methods=['GET'])
	def Handler00359_get():
		return Handler00359_post()

	@app.route('/api/pathtraver-00/Handler00359', methods=['POST'])
	def Handler00359_post():
		RESPONSE = ""

		param = ""
		for name in request.form.keys():
			if "Handler00359" in request.form.getlist(name):
				param = name
				break

		bar = "alsosafe"
		if param:
			lst = []
			lst.append('safe')
			lst.append(param)
			lst.append('moresafe')
			lst.pop(0)
			bar = lst[1]

		import pathlib
		import helpers.utils

		static_files = pathlib.Path(helpers.utils.TESTFILES_DIR)
		p = static_files / bar
		if p.exists():
			RESPONSE += ( f"File \'{escape_for_html(str(p))}\' exists." )
		else:
			RESPONSE += ( f"File \'{escape_for_html(str(p))}\' does not exist." )

		return RESPONSE

