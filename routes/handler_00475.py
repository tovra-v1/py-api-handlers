from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-01/Handler00475', methods=['GET'])
	def Handler00475_get():
		return Handler00475_post()

	@app.route('/api/weakrand-01/Handler00475', methods=['POST'])
	def Handler00475_post():
		RESPONSE = ""

		param = request.headers.get("Handler00475")
		if not param:
		    param = ""

		num = 106
		
		bar = "This should never happen" if (7*42) - num > 200 else param

		import random
		from helpers.utils import mysession

		num = 'Handler00475'[13:]
		user = f'Nancy{num}'
		cookie = f'rememberMe{num}'
		value = str(random.normalvariate())[2:]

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

