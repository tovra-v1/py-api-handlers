from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-01/Handler00476', methods=['GET'])
	def Handler00476_get():
		return Handler00476_post()

	@app.route('/api/weakrand-01/Handler00476', methods=['POST'])
	def Handler00476_post():
		RESPONSE = ""

		param = request.headers.get("Handler00476")
		if not param:
		    param = ""

		import helpers.utils
		bar = helpers.utils.escape_for_html(param)

		import random
		from helpers.utils import mysession

		num = 'Handler00476'[13:]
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

