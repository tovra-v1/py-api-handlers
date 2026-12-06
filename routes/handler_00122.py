from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-00/Handler00122', methods=['GET'])
	def Handler00122_get():
		return Handler00122_post()

	@app.route('/api/weakrand-00/Handler00122', methods=['POST'])
	def Handler00122_post():
		RESPONSE = ""

		param = request.form.get("Handler00122")
		if not param:
			param = ""

		import markupsafe
		
		bar = markupsafe.escape(param)

		import base64
		import secrets
		from helpers.utils import mysession

		num = 'Handler00122'[13:]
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

