from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/pathtraver-01/Handler00920', methods=['GET'])
	def Handler00920_get():
		return Handler00920_post()

	@app.route('/api/pathtraver-01/Handler00920', methods=['POST'])
	def Handler00920_post():
		RESPONSE = ""

		import urllib.parse
		
		query_string = request.query_string.decode('utf-8')
		paramLoc = query_string.find("Handler00920" + '=')
		if paramLoc == -1:
			return f"request.query_string did not contain expected parameter \'{"Handler00920"}\'."
		param = query_string[paramLoc + len("Handler00920") + 1:]
		ampLoc = param.find('&')
		if ampLoc != -1:
			param = param[:ampLoc]
		
		param = urllib.parse.unquote_plus(param)

		import configparser
		
		bar = 'safe!'
		conf73877 = configparser.ConfigParser()
		conf73877.add_section('section73877')
		conf73877.set('section73877', 'keyA-73877', 'a-Value')
		conf73877.set('section73877', 'keyB-73877', param)
		bar = conf73877.get('section73877', 'keyB-73877')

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

