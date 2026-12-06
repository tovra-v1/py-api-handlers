from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-03/Handler01134', methods=['GET'])
	def Handler01134_get():
		return Handler01134_post()

	@app.route('/api/weakrand-03/Handler01134', methods=['POST'])
	def Handler01134_post():
		RESPONSE = ""

		import helpers.separate_request
		scr = helpers.separate_request.request_wrapper(request)
		param = scr.get_safe_value("Handler01134")

		string43851 = 'help'
		string43851 += param
		string43851 += 'snapes on a plane'
		bar = string43851[4:-17]

		import secrets
		from helpers.utils import mysession

		num = 'Handler01134'[13:]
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

