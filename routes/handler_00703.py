from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-02/Handler00703', methods=['GET'])
	def Handler00703_get():
		return Handler00703_post()

	@app.route('/api/weakrand-02/Handler00703', methods=['POST'])
	def Handler00703_post():
		RESPONSE = ""

		param = request.args.get("Handler00703")
		if not param:
			param = ""

		superstring = f'65405{param}abcd'
		bar = superstring[len('65405'):len(superstring)-5]

		import random
		from helpers.utils import mysession

		num = 'Handler00703'[13:]
		user = f'SafeNancy{num}'
		cookie = f'rememberMe{num}'
		value = str(random.SystemRandom().normalvariate())[2:]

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

