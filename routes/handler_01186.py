from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-03/Handler01186', methods=['GET'])
	def Handler01186_get():
		return Handler01186_post()

	@app.route('/api/weakrand-03/Handler01186', methods=['POST'])
	def Handler01186_post():
		RESPONSE = ""

		values = request.form.getlist("Handler01186")
		param = ""
		if values:
			param = values[0]


		import random
		import base64
		from helpers.utils import mysession

		num = 'Handler01186'[13:]
		user = f'SafeBarbara{num}'
		cookie = f'rememberMe{num}'
		value = str(base64.b64encode(random.SystemRandom().randbytes(32)))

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


