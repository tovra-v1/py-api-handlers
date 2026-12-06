from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-01/Handler00386', methods=['GET'])
	def Handler00386_get():
		return Handler00386_post()

	@app.route('/api/weakrand-01/Handler00386', methods=['POST'])
	def Handler00386_post():
		RESPONSE = ""

		param = ""
		for name in request.form.keys():
			if "Handler00386" in request.form.getlist(name):
				param = name
				break

		import helpers.utils
		bar = helpers.utils.escape_for_html(param)

		import secrets
		from helpers.utils import mysession

		num = 'Handler00386'[13:]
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

