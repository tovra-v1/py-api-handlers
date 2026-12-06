from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-01/Handler00564', methods=['GET'])
	def Handler00564_get():
		return Handler00564_post()

	@app.route('/api/weakrand-01/Handler00564', methods=['POST'])
	def Handler00564_post():
		RESPONSE = ""

		param = ""
		headers = request.headers.getlist("Handler00564")
		
		if headers:
			param = headers[0]

		bar = param + '_SafeStuff'

		import random
		from helpers.utils import mysession

		num = 'Handler00564'[13:]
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

