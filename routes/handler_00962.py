from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-03/Handler00962', methods=['GET'])
	def Handler00962_get():
		return Handler00962_post()

	@app.route('/api/weakrand-03/Handler00962', methods=['POST'])
	def Handler00962_post():
		RESPONSE = ""

		import urllib.parse
		
		query_string = request.query_string.decode('utf-8')
		paramLoc = query_string.find("Handler00962" + '=')
		if paramLoc == -1:
			return f"request.query_string did not contain expected parameter \'{"Handler00962"}\'."
		param = query_string[paramLoc + len("Handler00962") + 1:]
		ampLoc = param.find('&')
		if ampLoc != -1:
			param = param[:ampLoc]
		
		param = urllib.parse.unquote_plus(param)

		string78857 = ''
		data12 = ''
		copy = string78857
		string78857 = ''
		string78857 += param
		copy += 'SomeOKString'
		bar = copy

		import base64
		import secrets
		from helpers.utils import mysession

		num = 'Handler00962'[13:]
		user = f'SafeTruman{num}'
		cookie = f'rememberMe{num}'
		value = secrets.token_urlsafe(32)

		if cookie in mysession and request.cookies.get(cookie) == mysession[cookie]:
			RESPONSE += (
				f'Welcome back: {user}<br/>'
			)
		else:
			mysession[cookie] = value
			RESPONSE += (
				f'{user} has been remembered with cookie:'
				f'{cookie} whose value is: {mysession[cookie]}<br/>'
			)

		return RESPONSE

