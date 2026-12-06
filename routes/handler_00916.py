from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/pathtraver-01/Handler00916', methods=['GET'])
	def Handler00916_get():
		return Handler00916_post()

	@app.route('/api/pathtraver-01/Handler00916', methods=['POST'])
	def Handler00916_post():
		RESPONSE = ""

		import urllib.parse
		
		query_string = request.query_string.decode('utf-8')
		paramLoc = query_string.find("Handler00916" + '=')
		if paramLoc == -1:
			return f"request.query_string did not contain expected parameter \'{"Handler00916"}\'."
		param = query_string[paramLoc + len("Handler00916") + 1:]
		ampLoc = param.find('&')
		if ampLoc != -1:
			param = param[:ampLoc]
		
		param = urllib.parse.unquote_plus(param)

		string53978 = 'help'
		string53978 += param
		string53978 += 'snapes on a plane'
		bar = string53978[4:-17]

		import helpers.utils

		try:
			fileName = f'{helpers.utils.TESTFILES_DIR}/{bar}'
			fd = open(fileName, 'wb')
			RESPONSE += (
				f'Now ready to write to file: {escape_for_html(fileName)}'
			)
		except IOError as e:
			RESPONSE += (
				f'Problem reading from file \'{escape_for_html(fileName)}\': '
				f'{escape_for_html(e.strerror)}'
			)
		finally:
			try:
				if fd is not None:
					fd.close()
			except IOError:
				pass # "// we tried..."

		return RESPONSE

