from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-01/Handler00473', methods=['GET'])
	def Handler00473_get():
		return Handler00473_post()

	@app.route('/api/weakrand-01/Handler00473', methods=['POST'])
	def Handler00473_post():
		RESPONSE = ""

		param = request.headers.get("Handler00473")
		if not param:
		    param = ""

		import helpers.utils
		bar = helpers.utils.escape_for_html(param)

		import random
		from helpers.utils import mysession

		num = 'Handler00473'[13:]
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

