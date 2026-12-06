from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-01/Handler00565', methods=['GET'])
	def Handler00565_get():
		return Handler00565_post()

	@app.route('/api/weakrand-01/Handler00565', methods=['POST'])
	def Handler00565_post():
		RESPONSE = ""

		param = ""
		headers = request.headers.getlist("Handler00565")
		
		if headers:
			param = headers[0]

		bar = param

		import secrets
		from helpers.utils import mysession

		num = 'Handler00565'[13:]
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

