from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/pathtraver-01/Handler01012', methods=['GET'])
	def Handler01012_get():
		return Handler01012_post()

	@app.route('/api/pathtraver-01/Handler01012', methods=['POST'])
	def Handler01012_post():
		RESPONSE = ""

		parts = request.path.split("/")
		param = parts[1]
		if not param:
			param = ""

		map72463 = {}
		map72463['keyA-72463'] = 'a-Value'
		map72463['keyB-72463'] = param
		map72463['keyC'] = 'another-Value'
		bar = "safe!"
		bar = map72463['keyB-72463']
		bar = map72463['keyA-72463']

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

