from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/pathtraver-01/Handler00921', methods=['GET'])
	def Handler00921_get():
		return Handler00921_post()

	@app.route('/api/pathtraver-01/Handler00921', methods=['POST'])
	def Handler00921_post():
		RESPONSE = ""

		import urllib.parse
		
		query_string = request.query_string.decode('utf-8')
		paramLoc = query_string.find("Handler00921" + '=')
		if paramLoc == -1:
			return f"request.query_string did not contain expected parameter \'{"Handler00921"}\'."
		param = query_string[paramLoc + len("Handler00921") + 1:]
		ampLoc = param.find('&')
		if ampLoc != -1:
			param = param[:ampLoc]
		
		param = urllib.parse.unquote_plus(param)

		num = 106
		
		bar = "This should never happen" if (7*42) - num > 200 else param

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

