from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/pathtraver-00/Handler00358', methods=['GET'])
	def Handler00358_get():
		return Handler00358_post()

	@app.route('/api/pathtraver-00/Handler00358', methods=['POST'])
	def Handler00358_post():
		RESPONSE = ""

		param = ""
		for name in request.form.keys():
			if "Handler00358" in request.form.getlist(name):
				param = name
				break

		map77851 = {}
		map77851['keyA-77851'] = 'a-Value'
		map77851['keyB-77851'] = param
		map77851['keyC'] = 'another-Value'
		bar = "safe!"
		bar = map77851['keyB-77851']
		bar = map77851['keyA-77851']

		import pathlib
		import helpers.utils

		static_files = pathlib.Path(helpers.utils.TESTFILES_DIR)
		p = static_files / bar
		if p.exists():
			RESPONSE += ( f"File \'{escape_for_html(str(p))}\' exists." )
		else:
			RESPONSE += ( f"File \'{escape_for_html(str(p))}\' does not exist." )

		return RESPONSE

