from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-03/Handler01133', methods=['GET'])
	def Handler01133_get():
		return Handler01133_post()

	@app.route('/api/weakrand-03/Handler01133', methods=['POST'])
	def Handler01133_post():
		RESPONSE = ""

		import helpers.separate_request
		scr = helpers.separate_request.request_wrapper(request)
		param = scr.get_safe_value("Handler01133")

		bar = "This should never happen"
		if 'should' in bar:
			bar = param

		import secrets
		from helpers.utils import mysession

		num = 'Handler01133'[13:]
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

