from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/pathtraver-01/Handler01011', methods=['GET'])
	def Handler01011_get():
		return Handler01011_post()

	@app.route('/api/pathtraver-01/Handler01011', methods=['POST'])
	def Handler01011_post():
		RESPONSE = ""

		parts = request.path.split("/")
		param = parts[1]
		if not param:
			param = ""

		import configparser
		
		bar = 'safe!'
		conf92400 = configparser.ConfigParser()
		conf92400.add_section('section92400')
		conf92400.set('section92400', 'keyA-92400', 'a_Value')
		conf92400.set('section92400', 'keyB-92400', param)
		bar = conf92400.get('section92400', 'keyA-92400')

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

