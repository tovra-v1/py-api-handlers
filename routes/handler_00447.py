from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/pathtraver-00/Handler00447', methods=['GET'])
	def Handler00447_get():
		return Handler00447_post()

	@app.route('/api/pathtraver-00/Handler00447', methods=['POST'])
	def Handler00447_post():
		RESPONSE = ""

		param = request.headers.get("Handler00447")
		if not param:
		    param = ""

		import configparser
		
		bar = 'safe!'
		conf23110 = configparser.ConfigParser()
		conf23110.add_section('section23110')
		conf23110.set('section23110', 'keyA-23110', 'a_Value')
		conf23110.set('section23110', 'keyB-23110', param)
		bar = conf23110.get('section23110', 'keyA-23110')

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

