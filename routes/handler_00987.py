from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/codeinj-00/Handler00987', methods=['GET'])
	def Handler00987_get():
		return Handler00987_post()

	@app.route('/api/codeinj-00/Handler00987', methods=['POST'])
	def Handler00987_post():
		RESPONSE = ""

		import urllib.parse
		
		query_string = request.query_string.decode('utf-8')
		paramLoc = query_string.find("Handler00987" + '=')
		if paramLoc == -1:
			return f"request.query_string did not contain expected parameter \'{"Handler00987"}\'."
		param = query_string[paramLoc + len("Handler00987") + 1:]
		ampLoc = param.find('&')
		if ampLoc != -1:
			param = param[:ampLoc]
		
		param = urllib.parse.unquote_plus(param)

		import configparser
		
		bar = 'safe!'
		conf35919 = configparser.ConfigParser()
		conf35919.add_section('section35919')
		conf35919.set('section35919', 'keyA-35919', 'a_Value')
		conf35919.set('section35919', 'keyB-35919', param)
		bar = conf35919.get('section35919', 'keyA-35919')

		if not bar.startswith('\'') or not bar.endswith('\'') or '\'' in bar[1:-1]:
			RESPONSE += (
				"Eval argument must be a plain string literal."
			)
			return RESPONSE		

		try:
			RESPONSE += (
				eval(bar)
			)
		except:
			RESPONSE += (
				f'Error evaluating expression \'{escape_for_html(bar)}\''
			)

		return RESPONSE

