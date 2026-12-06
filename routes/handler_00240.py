from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-00/Handler00240', methods=['GET'])
	def Handler00240_get():
		return Handler00240_post()

	@app.route('/api/weakrand-00/Handler00240', methods=['POST'])
	def Handler00240_post():
		RESPONSE = ""

		values = request.form.getlist("Handler00240")
		param = ""
		if values:
			param = values[0]

		bar = ''
		if param:
			bar = param.split(' ')[0]

		import random
		import base64
		from helpers.utils import mysession

		num = 'Handler00240'[13:]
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

