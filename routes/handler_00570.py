from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-01/Handler00570', methods=['GET'])
	def Handler00570_get():
		return Handler00570_post()

	@app.route('/api/weakrand-01/Handler00570', methods=['POST'])
	def Handler00570_post():
		RESPONSE = ""

		param = ""
		headers = request.headers.getlist("Handler00570")
		
		if headers:
			param = headers[0]

		bar = param

		import base64
		import secrets
		from helpers.utils import mysession

		num = 'Handler00570'[13:]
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

