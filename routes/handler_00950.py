from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-03/Handler00950', methods=['GET'])
	def Handler00950_get():
		return Handler00950_post()

	@app.route('/api/weakrand-03/Handler00950', methods=['POST'])
	def Handler00950_post():
		RESPONSE = ""

		import urllib.parse
		
		query_string = request.query_string.decode('utf-8')
		paramLoc = query_string.find("Handler00950" + '=')
		if paramLoc == -1:
			return f"request.query_string did not contain expected parameter \'{"Handler00950"}\'."
		param = query_string[paramLoc + len("Handler00950") + 1:]
		ampLoc = param.find('&')
		if ampLoc != -1:
			param = param[:ampLoc]
		
		param = urllib.parse.unquote_plus(param)

		map30101 = {}
		map30101['keyA-30101'] = 'a-Value'
		map30101['keyB-30101'] = param
		map30101['keyC'] = 'another-Value'
		bar = map30101['keyB-30101']

		import random
		from helpers.utils import mysession

		num = 'Handler00950'[13:]
		user = f'Randall{num}'
		cookie = f'rememberMe{num}'
		value = str(random.random())[2:]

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

