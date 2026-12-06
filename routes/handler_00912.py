from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/pathtraver-01/Handler00912', methods=['GET'])
	def Handler00912_get():
		return Handler00912_post()

	@app.route('/api/pathtraver-01/Handler00912', methods=['POST'])
	def Handler00912_post():
		RESPONSE = ""

		import urllib.parse
		
		query_string = request.query_string.decode('utf-8')
		paramLoc = query_string.find("Handler00912" + '=')
		if paramLoc == -1:
			return f"request.query_string did not contain expected parameter \'{"Handler00912"}\'."
		param = query_string[paramLoc + len("Handler00912") + 1:]
		ampLoc = param.find('&')
		if ampLoc != -1:
			param = param[:ampLoc]
		
		param = urllib.parse.unquote_plus(param)

		import configparser
		
		bar = 'safe!'
		conf47346 = configparser.ConfigParser()
		conf47346.add_section('section47346')
		conf47346.set('section47346', 'keyA-47346', 'a_Value')
		conf47346.set('section47346', 'keyB-47346', param)
		bar = conf47346.get('section47346', 'keyA-47346')

		import helpers.utils

		fileName = None
		fd = None

		if '../' in bar:
			RESPONSE += (
				'File name must not include \'../\''
			)
			return RESPONSE

		try:
			fileName = f'{helpers.utils.TESTFILES_DIR}/{bar}'
			fd = open(fileName, 'rb')
			RESPONSE += (
				f'The beginning of file: \'{escape_for_html(fileName)}\' is:\n\n'
				f'{escape_for_html(fd.read(1000).decode('utf-8'))}'
			)
		except IOError as e:
			RESPONSE += (
				f'Problem reading from file \'{{escape_for_html(fileName)}}\': '
				f'{escape_for_html(e.strerror)}'
			)
		finally:
			try:
				if fd is not None:
					fd.close()
			except IOError:
				pass # "// we tried..."

		return RESPONSE

