from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-00/Handler00136', methods=['GET'])
	def Handler00136_get():
		return Handler00136_post()

	@app.route('/api/weakrand-00/Handler00136', methods=['POST'])
	def Handler00136_post():
		RESPONSE = ""

		param = request.form.get("Handler00136")
		if not param:
			param = ""

		string14469 = ''
		data12 = ''
		copy = string14469
		string14469 = ''
		string14469 += param
		copy += 'SomeOKString'
		bar = copy

		import random
		import base64
		from helpers.utils import mysession

		num = 'Handler00136'[13:]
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

