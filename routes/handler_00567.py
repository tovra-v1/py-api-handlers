from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-01/Handler00567', methods=['GET'])
	def Handler00567_get():
		return Handler00567_post()

	@app.route('/api/weakrand-01/Handler00567', methods=['POST'])
	def Handler00567_post():
		RESPONSE = ""

		param = ""
		headers = request.headers.getlist("Handler00567")
		
		if headers:
			param = headers[0]

		import html
		
		bar = html.escape(param)

		import secrets
		from helpers.utils import mysession

		num = 'Handler00567'[13:]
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

