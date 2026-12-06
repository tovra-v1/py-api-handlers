from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-00/Handler00124', methods=['GET'])
	def Handler00124_get():
		return Handler00124_post()

	@app.route('/api/weakrand-00/Handler00124', methods=['POST'])
	def Handler00124_post():
		RESPONSE = ""

		param = request.form.get("Handler00124")
		if not param:
			param = ""

		bar = ''
		if param:
			bar = param.split(' ')[0]

		import base64
		import secrets
		from helpers.utils import mysession

		num = 'Handler00124'[13:]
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

