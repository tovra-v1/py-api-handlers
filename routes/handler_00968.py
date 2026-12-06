from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-03/Handler00968', methods=['GET'])
	def Handler00968_get():
		return Handler00968_post()

	@app.route('/api/weakrand-03/Handler00968', methods=['POST'])
	def Handler00968_post():
		RESPONSE = ""

		import urllib.parse
		
		query_string = request.query_string.decode('utf-8')
		paramLoc = query_string.find("Handler00968" + '=')
		if paramLoc == -1:
			return f"request.query_string did not contain expected parameter \'{"Handler00968"}\'."
		param = query_string[paramLoc + len("Handler00968") + 1:]
		ampLoc = param.find('&')
		if ampLoc != -1:
			param = param[:ampLoc]
		
		param = urllib.parse.unquote_plus(param)

		num = 106
		
		bar = "This_should_always_happen" if 7 * 18 + num > 200 else param

		import random
		import base64
		from helpers.utils import mysession

		num = 'Handler00968'[13:]
		user = f'SafeBarbara{num}'
		cookie = f'rememberMe{num}'
		value = str(base64.b64encode(random.SystemRandom().randbytes(32)))

		if cookie in mysession and request.cookies.get(cookie) == mysession[cookie]:
			RESPONSE += (
				f'Welcome back: {user}<br/>'
			)
		else:
			mysession[cookie] = value
			RESPONSE += (
				f'{user} has been remembered with cookie: '
				f'{cookie} whose value is: {mysession[cookie]}<br/>'
			)

		return RESPONSE

