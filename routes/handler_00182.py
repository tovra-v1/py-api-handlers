from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/pathtraver-00/Handler00182', methods=['GET'])
	def Handler00182_get():
		return Handler00182_post()

	@app.route('/api/pathtraver-00/Handler00182', methods=['POST'])
	def Handler00182_post():
		RESPONSE = ""

		values = request.form.getlist("Handler00182")
		param = ""
		if values:
			param = values[0]

		string35995 = 'help'
		string35995 += param
		string35995 += 'snapes on a plane'
		bar = string35995[4:-17]

		import pathlib
		import helpers.utils

		try:
			static_files = pathlib.Path(helpers.utils.TESTFILES_DIR)
			p = static_files / bar
			RESPONSE += (
				f'The beginning of file: \'{escape_for_html(str(p))}\' is:\n\n'
				f'{escape_for_html(p.read_text()[:1000])}'
			)
		except OSError:
			RESPONSE += (
				f'Problem reading from file \'{{escape_for_html(fileName)}}\': '
				f'{escape_for_html(e.strerror)}'
			)

		return RESPONSE

