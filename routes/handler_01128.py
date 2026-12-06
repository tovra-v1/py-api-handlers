from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-03/Handler01128', methods=['GET'])
	def Handler01128_get():
		return Handler01128_post()

	@app.route('/api/weakrand-03/Handler01128', methods=['POST'])
	def Handler01128_post():
		RESPONSE = ""

		import helpers.separate_request
		scr = helpers.separate_request.request_wrapper(request)
		param = scr.get_safe_value("Handler01128")

		string7098 = 'help'
		string7098 += param
		string7098 += 'snapes on a plane'
		bar = string7098[4:-17]

		import random
		import base64
		from helpers.utils import mysession

		num = 'Handler01128'[13:]
		user = f'Barbara{num}'
		cookie = f'rememberMe{num}'
		value = str(base64.b64encode(random.randbytes(32)))

		if cookie in mysession and request.cookies.get(cookie) == mysession[cookie]:
			RESPONSE += (
				f'Welcome back: {user}<br/>'
			)
		else:
			mysession[cookie] = value
			RESPONSE += (
				f'{user} has been remembered with cookie: '
				f'{cookie} whose value is: {mysession[cookie]}<br/>'
			)

		return RESPONSE

