from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-01/Handler00556', methods=['GET'])
	def Handler00556_get():
		return Handler00556_post()

	@app.route('/api/weakrand-01/Handler00556', methods=['POST'])
	def Handler00556_post():
		RESPONSE = ""

		param = ""
		headers = request.headers.getlist("Handler00556")
		
		if headers:
			param = headers[0]

		bar = param

		import random
		from helpers.utils import mysession

		num = 'Handler00556'[13:]
		user = f'Randy{num}'
		cookie = f'rememberMe{num}'
		value = str(random.getrandbits(32))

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

