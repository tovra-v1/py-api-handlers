from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/pathtraver-00/Handler00527', methods=['GET'])
	def Handler00527_get():
		return Handler00527_post()

	@app.route('/api/pathtraver-00/Handler00527', methods=['POST'])
	def Handler00527_post():
		RESPONSE = ""

		param = ""
		headers = request.headers.getlist("Handler00527")
		
		if headers:
			param = headers[0]

		bar = "This should never happen"
		if 'should' in bar:
			bar = param

		import pathlib
		import helpers.utils

		try:
			static_files = pathlib.Path(helpers.utils.TESTFILES_DIR)
			p = (static_files / bar).resolve()

			if not str(p).startswith(str(static_files)):
				RESPONSE += (
					"Invalid Path."
				)
				return RESPONSE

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

