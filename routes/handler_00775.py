from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-02/Handler00775', methods=['GET'])
	def Handler00775_get():
		return Handler00775_post()

	@app.route('/api/weakrand-02/Handler00775', methods=['POST'])
	def Handler00775_post():
		RESPONSE = ""

		values = request.args.getlist("Handler00775")
		param = ""
		if values:
			param = values[0]

		bar = param

		import random
		from helpers.utils import mysession

		num = 'Handler00775'[13:]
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

