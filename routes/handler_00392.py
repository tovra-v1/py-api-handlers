from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-01/Handler00392', methods=['GET'])
	def Handler00392_get():
		return Handler00392_post()

	@app.route('/api/weakrand-01/Handler00392', methods=['POST'])
	def Handler00392_post():
		RESPONSE = ""

		param = ""
		for name in request.form.keys():
			if "Handler00392" in request.form.getlist(name):
				param = name
				break

		import html
		
		bar = html.escape(param)

		import base64
		import secrets
		from helpers.utils import mysession

		num = 'Handler00392'[13:]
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

