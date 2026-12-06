from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-03/Handler01056', methods=['GET'])
	def Handler01056_get():
		return Handler01056_post()

	@app.route('/api/weakrand-03/Handler01056', methods=['POST'])
	def Handler01056_post():
		RESPONSE = ""

		parts = request.path.split("/")
		param = parts[1]
		if not param:
			param = ""

		string93343 = ''
		data12 = ''
		copy = string93343
		string93343 = ''
		string93343 += param
		copy += 'SomeOKString'
		bar = copy

		import base64
		import secrets
		from helpers.utils import mysession

		num = 'Handler01056'[13:]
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

