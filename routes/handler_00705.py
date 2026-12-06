from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-02/Handler00705', methods=['GET'])
	def Handler00705_get():
		return Handler00705_post()

	@app.route('/api/weakrand-02/Handler00705', methods=['POST'])
	def Handler00705_post():
		RESPONSE = ""

		param = request.args.get("Handler00705")
		if not param:
			param = ""

		import html
		
		bar = html.escape(param)

		import random
		from helpers.utils import mysession

		num = 'Handler00705'[13:]
		user = f'SafeRandall{num}'
		cookie = f'rememberMe{num}'
		value = str(random.SystemRandom().random())[2:]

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

