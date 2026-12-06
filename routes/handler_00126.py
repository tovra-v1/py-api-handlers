from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-00/Handler00126', methods=['GET'])
	def Handler00126_get():
		return Handler00126_post()

	@app.route('/api/weakrand-00/Handler00126', methods=['POST'])
	def Handler00126_post():
		RESPONSE = ""

		param = request.form.get("Handler00126")
		if not param:
			param = ""

		import html
		
		bar = html.escape(param)

		import base64
		import secrets
		from helpers.utils import mysession

		num = 'Handler00126'[13:]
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

