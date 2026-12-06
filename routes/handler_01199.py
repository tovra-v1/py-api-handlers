from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-04/Handler01199', methods=['GET'])
	def Handler01199_get():
		return Handler01199_post()

	@app.route('/api/weakrand-04/Handler01199', methods=['POST'])
	def Handler01199_post():
		RESPONSE = ""

		param = ""
		headers = request.headers.getlist("Handler01199")
		
		if headers:
			param = headers[0]


		import random
		from helpers.utils import mysession

		num = 'Handler01199'[13:]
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


