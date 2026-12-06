from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/pathtraver-01/Handler00664', methods=['GET'])
	def Handler00664_get():
		return Handler00664_post()

	@app.route('/api/pathtraver-01/Handler00664', methods=['POST'])
	def Handler00664_post():
		RESPONSE = ""

		param = request.args.get("Handler00664")
		if not param:
			param = ""

		import configparser
		
		bar = 'safe!'
		conf55264 = configparser.ConfigParser()
		conf55264.add_section('section55264')
		conf55264.set('section55264', 'keyA-55264', 'a_Value')
		conf55264.set('section55264', 'keyB-55264', param)
		bar = conf55264.get('section55264', 'keyA-55264')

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

