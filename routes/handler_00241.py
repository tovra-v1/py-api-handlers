from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-00/Handler00241', methods=['GET'])
	def Handler00241_get():
		return Handler00241_post()

	@app.route('/api/weakrand-00/Handler00241', methods=['POST'])
	def Handler00241_post():
		RESPONSE = ""

		values = request.form.getlist("Handler00241")
		param = ""
		if values:
			param = values[0]

		bar = param

		import random
		from helpers.utils import mysession

		num = 'Handler00241'[13:]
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

