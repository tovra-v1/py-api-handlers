from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/pathtraver-01/Handler00746', methods=['GET'])
	def Handler00746_get():
		return Handler00746_post()

	@app.route('/api/pathtraver-01/Handler00746', methods=['POST'])
	def Handler00746_post():
		RESPONSE = ""

		values = request.args.getlist("Handler00746")
		param = ""
		if values:
			param = values[0]

		map25489 = {}
		map25489['keyA-25489'] = 'a-Value'
		map25489['keyB-25489'] = param
		map25489['keyC'] = 'another-Value'
		bar = "safe!"
		bar = map25489['keyB-25489']
		bar = map25489['keyA-25489']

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

