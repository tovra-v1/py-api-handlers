from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-02/Handler00786', methods=['GET'])
	def Handler00786_get():
		return Handler00786_post()

	@app.route('/api/weakrand-02/Handler00786', methods=['POST'])
	def Handler00786_post():
		RESPONSE = ""

		values = request.args.getlist("Handler00786")
		param = ""
		if values:
			param = values[0]

		import html
		
		bar = html.escape(param)

		import random
		from helpers.utils import mysession

		num = 'Handler00786'[13:]
		user = f'SafeRandy{num}'
		cookie = f'rememberMe{num}'
		value = str(random.SystemRandom().getrandbits(32))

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

