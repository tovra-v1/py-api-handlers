from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/pathtraver-00/Handler00092', methods=['GET'])
	def Handler00092_get():
		return Handler00092_post()

	@app.route('/api/pathtraver-00/Handler00092', methods=['POST'])
	def Handler00092_post():
		RESPONSE = ""

		param = request.form.get("Handler00092")
		if not param:
			param = ""

		map56743 = {}
		map56743['keyA-56743'] = 'a-Value'
		map56743['keyB-56743'] = param
		map56743['keyC'] = 'another-Value'
		bar = map56743['keyB-56743']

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

