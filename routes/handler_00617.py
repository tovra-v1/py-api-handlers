from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/pathtraver-01/Handler00617', methods=['GET'])
	def Handler00617_get():
		return Handler00617_post()

	@app.route('/api/pathtraver-01/Handler00617', methods=['POST'])
	def Handler00617_post():
		RESPONSE = ""

		import helpers.utils
		param = ""
		
		for name in request.headers.keys():
			if name.lower() in helpers.utils.commonHeaderNames:
				continue
		
			if request.headers.get_all(name):
				param = name
				break

		string61762 = 'help'
		string61762 += param
		string61762 += 'snapes on a plane'
		bar = string61762[4:-17]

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

