from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-01/Handler00576', methods=['GET'])
	def Handler00576_get():
		return Handler00576_post()

	@app.route('/api/weakrand-01/Handler00576', methods=['POST'])
	def Handler00576_post():
		RESPONSE = ""

		param = ""
		headers = request.headers.getlist("Handler00576")
		
		if headers:
			param = headers[0]

		string24315 = 'help'
		string24315 += param
		string24315 += 'snapes on a plane'
		bar = string24315[4:-17]

		import random
		from helpers.utils import mysession

		num = 'Handler00576'[13:]
		user = f'SafeIsaac{num}'
		cookie = f'rememberMe{num}'
		value = str(random.SystemRandom().randint(0, 2**32))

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

