from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/trustbound-00/Handler00985', methods=['GET'])
	def Handler00985_get():
		return Handler00985_post()

	@app.route('/api/trustbound-00/Handler00985', methods=['POST'])
	def Handler00985_post():
		RESPONSE = ""

		import urllib.parse
		
		query_string = request.query_string.decode('utf-8')
		paramLoc = query_string.find("Handler00985" + '=')
		if paramLoc == -1:
			return f"request.query_string did not contain expected parameter \'{"Handler00985"}\'."
		param = query_string[paramLoc + len("Handler00985") + 1:]
		ampLoc = param.find('&')
		if ampLoc != -1:
			param = param[:ampLoc]
		
		param = urllib.parse.unquote_plus(param)

		num = 106
		
		bar = "This_should_always_happen" if 7 * 18 + num > 200 else param

		import flask

		flask.session[bar] = '12345'

		RESPONSE += (
			f'Item: \'{escape_for_html(bar)}'
			'\' with value: 12345 saved in session.'
		)

		return RESPONSE

