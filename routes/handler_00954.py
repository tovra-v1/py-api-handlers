from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-03/Handler00954', methods=['GET'])
	def Handler00954_get():
		return Handler00954_post()

	@app.route('/api/weakrand-03/Handler00954', methods=['POST'])
	def Handler00954_post():
		RESPONSE = ""

		import urllib.parse
		
		query_string = request.query_string.decode('utf-8')
		paramLoc = query_string.find("Handler00954" + '=')
		if paramLoc == -1:
			return f"request.query_string did not contain expected parameter \'{"Handler00954"}\'."
		param = query_string[paramLoc + len("Handler00954") + 1:]
		ampLoc = param.find('&')
		if ampLoc != -1:
			param = param[:ampLoc]
		
		param = urllib.parse.unquote_plus(param)

		map36088 = {}
		map36088['keyA-36088'] = 'a-Value'
		map36088['keyB-36088'] = param
		map36088['keyC'] = 'another-Value'
		bar = "safe!"
		bar = map36088['keyB-36088']
		bar = map36088['keyA-36088']

		import secrets
		from helpers.utils import mysession

		num = 'Handler00954'[13:]
		user = f'SafeRicky{num}'
		cookie = f'rememberMe{num}'
		value = str(secrets.randbits(32))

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

