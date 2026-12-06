from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-00/Handler00230', methods=['GET'])
	def Handler00230_get():
		return Handler00230_post()

	@app.route('/api/weakrand-00/Handler00230', methods=['POST'])
	def Handler00230_post():
		RESPONSE = ""

		values = request.form.getlist("Handler00230")
		param = ""
		if values:
			param = values[0]

		bar = param + '_SafeStuff'

		import secrets
		from helpers.utils import mysession

		num = 'Handler00230'[13:]
		user = f'SafeRobbie{num}'
		cookie = f'rememberMe{num}'
		value = str(secrets.randbelow(2**32))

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

