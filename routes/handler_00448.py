from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/pathtraver-00/Handler00448', methods=['GET'])
	def Handler00448_get():
		return Handler00448_post()

	@app.route('/api/pathtraver-00/Handler00448', methods=['POST'])
	def Handler00448_post():
		RESPONSE = ""

		param = request.headers.get("Handler00448")
		if not param:
		    param = ""

		import configparser
		
		bar = 'safe!'
		conf57737 = configparser.ConfigParser()
		conf57737.add_section('section57737')
		conf57737.set('section57737', 'keyA-57737', 'a_Value')
		conf57737.set('section57737', 'keyB-57737', param)
		bar = conf57737.get('section57737', 'keyA-57737')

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

