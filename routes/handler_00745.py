from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/pathtraver-01/Handler00745', methods=['GET'])
	def Handler00745_get():
		return Handler00745_post()

	@app.route('/api/pathtraver-01/Handler00745', methods=['POST'])
	def Handler00745_post():
		RESPONSE = ""

		values = request.args.getlist("Handler00745")
		param = ""
		if values:
			param = values[0]

		import configparser
		
		bar = 'safe!'
		conf97281 = configparser.ConfigParser()
		conf97281.add_section('section97281')
		conf97281.set('section97281', 'keyA-97281', 'a_Value')
		conf97281.set('section97281', 'keyB-97281', param)
		bar = conf97281.get('section97281', 'keyA-97281')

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

