from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-00/Handler00036', methods=['GET'])
	def Handler00036_get():
		response = make_response(render_template('web/weakrand-00/Handler00036.html'))
		response.set_cookie('Handler00036', 'whatever',
			max_age=60*3,
			secure=True,
			path=request.path,
			domain='localhost')
		return response
		return Handler00036_post()

	@app.route('/api/weakrand-00/Handler00036', methods=['POST'])
	def Handler00036_post():
		RESPONSE = ""

		import urllib.parse
		param = urllib.parse.unquote_plus(request.cookies.get("Handler00036", "noCookieValueSupplied"))

		bar = param

		import secrets
		from helpers.utils import mysession

		num = 'Handler00036'[13:]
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

