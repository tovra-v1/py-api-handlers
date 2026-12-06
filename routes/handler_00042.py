from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-00/Handler00042', methods=['GET'])
	def Handler00042_get():
		response = make_response(render_template('web/weakrand-00/Handler00042.html'))
		response.set_cookie('Handler00042', 'whatever',
			max_age=60*3,
			secure=True,
			path=request.path,
			domain='localhost')
		return response
		return Handler00042_post()

	@app.route('/api/weakrand-00/Handler00042', methods=['POST'])
	def Handler00042_post():
		RESPONSE = ""

		import urllib.parse
		param = urllib.parse.unquote_plus(request.cookies.get("Handler00042", "noCookieValueSupplied"))

		map52993 = {}
		map52993['keyA-52993'] = 'a-Value'
		map52993['keyB-52993'] = param
		map52993['keyC'] = 'another-Value'
		bar = "safe!"
		bar = map52993['keyB-52993']
		bar = map52993['keyA-52993']

		import base64
		import secrets
		from helpers.utils import mysession

		num = 'Handler00042'[13:]
		user = f'SafeTheo{num}'
		cookie = f'rememberMe{num}'
		value = secrets.token_hex(32)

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

