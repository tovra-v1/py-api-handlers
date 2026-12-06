from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-04/Handler01205', methods=['GET'])
	def Handler01205_get():
		return Handler01205_post()

	@app.route('/api/weakrand-04/Handler01205', methods=['POST'])
	def Handler01205_post():
		RESPONSE = ""

		param = request.args.get("Handler01205")
		if not param:
			param = ""


		import secrets
		from helpers.utils import mysession

		num = 'Handler01205'[13:]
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


