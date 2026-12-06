from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-00/Handler00041', methods=['GET'])
	def Handler00041_get():
		response = make_response(render_template('web/weakrand-00/Handler00041.html'))
		response.set_cookie('Handler00041', 'whatever',
			max_age=60*3,
			secure=True,
			path=request.path,
			domain='localhost')
		return response
		return Handler00041_post()

	@app.route('/api/weakrand-00/Handler00041', methods=['POST'])
	def Handler00041_post():
		RESPONSE = ""

		import urllib.parse
		param = urllib.parse.unquote_plus(request.cookies.get("Handler00041", "noCookieValueSupplied"))

		bar = param + '_SafeStuff'

		import base64
		import secrets
		from helpers.utils import mysession

		num = 'Handler00041'[13:]
		user = f'SafeToby{num}'
		cookie = f'rememberMe{num}'
		value = base64.b64encode(secrets.token_bytes(32))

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

