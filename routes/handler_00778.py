from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-02/Handler00778', methods=['GET'])
	def Handler00778_get():
		return Handler00778_post()

	@app.route('/api/weakrand-02/Handler00778', methods=['POST'])
	def Handler00778_post():
		RESPONSE = ""

		values = request.args.getlist("Handler00778")
		param = ""
		if values:
			param = values[0]

		string62476 = ''
		data12 = ''
		copy = string62476
		string62476 = ''
		string62476 += param
		copy += 'SomeOKString'
		bar = copy

		import base64
		import secrets
		from helpers.utils import mysession

		num = 'Handler00778'[13:]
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

