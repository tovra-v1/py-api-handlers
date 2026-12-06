from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-02/Handler00698', methods=['GET'])
	def Handler00698_get():
		return Handler00698_post()

	@app.route('/api/weakrand-02/Handler00698', methods=['POST'])
	def Handler00698_post():
		RESPONSE = ""

		param = request.args.get("Handler00698")
		if not param:
			param = ""

		bar = param

		import base64
		import secrets
		from helpers.utils import mysession

		num = 'Handler00698'[13:]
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

