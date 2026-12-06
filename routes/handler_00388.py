from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-01/Handler00388', methods=['GET'])
	def Handler00388_get():
		return Handler00388_post()

	@app.route('/api/weakrand-01/Handler00388', methods=['POST'])
	def Handler00388_post():
		RESPONSE = ""

		param = ""
		for name in request.form.keys():
			if "Handler00388" in request.form.getlist(name):
				param = name
				break

		bar = param + '_SafeStuff'

		import secrets
		from helpers.utils import mysession

		num = 'Handler00388'[13:]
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

