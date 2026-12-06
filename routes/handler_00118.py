from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-00/Handler00118', methods=['GET'])
	def Handler00118_get():
		return Handler00118_post()

	@app.route('/api/weakrand-00/Handler00118', methods=['POST'])
	def Handler00118_post():
		RESPONSE = ""

		param = request.form.get("Handler00118")
		if not param:
			param = ""

		bar = "This should never happen"
		if 'should' in bar:
			bar = param

		import secrets
		from helpers.utils import mysession

		num = 'Handler00118'[13:]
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

