from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-04/Handler01194', methods=['GET'])
	def Handler01194_get():
		return Handler01194_post()

	@app.route('/api/weakrand-04/Handler01194', methods=['POST'])
	def Handler01194_post():
		RESPONSE = ""

		param = request.stream


		import random
		from helpers.utils import mysession

		num = 'Handler01194'[13:]
		user = f'Isaac{num}'
		cookie = f'rememberMe{num}'
		value = str(random.randint(0, 2**32))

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


