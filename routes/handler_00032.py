from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-00/Handler00032', methods=['GET'])
	def Handler00032_get():
		response = make_response(render_template('web/weakrand-00/Handler00032.html'))
		response.set_cookie('Handler00032', 'whatever',
			max_age=60*3,
			secure=True,
			path=request.path,
			domain='localhost')
		return response
		return Handler00032_post()

	@app.route('/api/weakrand-00/Handler00032', methods=['POST'])
	def Handler00032_post():
		RESPONSE = ""

		import urllib.parse
		param = urllib.parse.unquote_plus(request.cookies.get("Handler00032", "noCookieValueSupplied"))

		map66646 = {}
		map66646['keyA-66646'] = 'a-Value'
		map66646['keyB-66646'] = param
		map66646['keyC'] = 'another-Value'
		bar = "safe!"
		bar = map66646['keyB-66646']
		bar = map66646['keyA-66646']

		import secrets
		from helpers.utils import mysession

		num = 'Handler00032'[13:]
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

