from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-03/Handler01131', methods=['GET'])
	def Handler01131_get():
		return Handler01131_post()

	@app.route('/api/weakrand-03/Handler01131', methods=['POST'])
	def Handler01131_post():
		RESPONSE = ""

		import helpers.separate_request
		scr = helpers.separate_request.request_wrapper(request)
		param = scr.get_safe_value("Handler01131")

		string37417 = 'help'
		string37417 += param
		string37417 += 'snapes on a plane'
		bar = string37417[4:-17]

		import random
		from helpers.utils import mysession

		num = 'Handler01131'[13:]
		user = f'Randall{num}'
		cookie = f'rememberMe{num}'
		value = str(random.random())[2:]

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

