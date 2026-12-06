from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-00/Handler00233', methods=['GET'])
	def Handler00233_get():
		return Handler00233_post()

	@app.route('/api/weakrand-00/Handler00233', methods=['POST'])
	def Handler00233_post():
		RESPONSE = ""

		values = request.form.getlist("Handler00233")
		param = ""
		if values:
			param = values[0]

		bar = "alsosafe"
		if param:
			lst = []
			lst.append('safe')
			lst.append(param)
			lst.append('moresafe')
			lst.pop(0)
			bar = lst[1]

		import base64
		import secrets
		from helpers.utils import mysession

		num = 'Handler00233'[13:]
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

