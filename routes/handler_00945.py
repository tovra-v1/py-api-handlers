from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-03/Handler00945', methods=['GET'])
	def Handler00945_get():
		return Handler00945_post()

	@app.route('/api/weakrand-03/Handler00945', methods=['POST'])
	def Handler00945_post():
		RESPONSE = ""

		import urllib.parse
		
		query_string = request.query_string.decode('utf-8')
		paramLoc = query_string.find("Handler00945" + '=')
		if paramLoc == -1:
			return f"request.query_string did not contain expected parameter \'{"Handler00945"}\'."
		param = query_string[paramLoc + len("Handler00945") + 1:]
		ampLoc = param.find('&')
		if ampLoc != -1:
			param = param[:ampLoc]
		
		param = urllib.parse.unquote_plus(param)

		map54148 = {}
		map54148['keyA-54148'] = 'a-Value'
		map54148['keyB-54148'] = param
		map54148['keyC'] = 'another-Value'
		bar = "safe!"
		bar = map54148['keyB-54148']
		bar = map54148['keyA-54148']

		import random
		from helpers.utils import mysession

		num = 'Handler00945'[13:]
		user = f'Randy{num}'
		cookie = f'rememberMe{num}'
		value = str(random.getrandbits(32))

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

