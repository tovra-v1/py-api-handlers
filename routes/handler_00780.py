from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-02/Handler00780', methods=['GET'])
	def Handler00780_get():
		return Handler00780_post()

	@app.route('/api/weakrand-02/Handler00780', methods=['POST'])
	def Handler00780_post():
		RESPONSE = ""

		values = request.args.getlist("Handler00780")
		param = ""
		if values:
			param = values[0]

		map73537 = {}
		map73537['keyA-73537'] = 'a-Value'
		map73537['keyB-73537'] = param
		map73537['keyC'] = 'another-Value'
		bar = "safe!"
		bar = map73537['keyB-73537']
		bar = map73537['keyA-73537']

		import base64
		import secrets
		from helpers.utils import mysession

		num = 'Handler00780'[13:]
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

