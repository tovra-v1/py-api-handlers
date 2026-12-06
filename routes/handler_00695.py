from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-02/Handler00695', methods=['GET'])
	def Handler00695_get():
		return Handler00695_post()

	@app.route('/api/weakrand-02/Handler00695', methods=['POST'])
	def Handler00695_post():
		RESPONSE = ""

		param = request.args.get("Handler00695")
		if not param:
			param = ""

		bar = param

		import base64
		import secrets
		from helpers.utils import mysession

		num = 'Handler00695'[13:]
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

