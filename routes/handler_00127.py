from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-00/Handler00127', methods=['GET'])
	def Handler00127_get():
		return Handler00127_post()

	@app.route('/api/weakrand-00/Handler00127', methods=['POST'])
	def Handler00127_post():
		RESPONSE = ""

		param = request.form.get("Handler00127")
		if not param:
			param = ""

		superstring = f'10116{param}abcd'
		bar = superstring[len('10116'):len(superstring)-5]

		import base64
		import secrets
		from helpers.utils import mysession

		num = 'Handler00127'[13:]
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

