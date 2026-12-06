from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-03/Handler00952', methods=['GET'])
	def Handler00952_get():
		return Handler00952_post()

	@app.route('/api/weakrand-03/Handler00952', methods=['POST'])
	def Handler00952_post():
		RESPONSE = ""

		import urllib.parse
		
		query_string = request.query_string.decode('utf-8')
		paramLoc = query_string.find("Handler00952" + '=')
		if paramLoc == -1:
			return f"request.query_string did not contain expected parameter \'{"Handler00952"}\'."
		param = query_string[paramLoc + len("Handler00952") + 1:]
		ampLoc = param.find('&')
		if ampLoc != -1:
			param = param[:ampLoc]
		
		param = urllib.parse.unquote_plus(param)

		string53768 = 'help'
		string53768 += param
		string53768 += 'snapes on a plane'
		bar = string53768[4:-17]

		import secrets
		from helpers.utils import mysession

		num = 'Handler00952'[13:]
		user = f'SafeRobbie{num}'
		cookie = f'rememberMe{num}'
		value = str(secrets.randbelow(2**32))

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

