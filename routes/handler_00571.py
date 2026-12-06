from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-01/Handler00571', methods=['GET'])
	def Handler00571_get():
		return Handler00571_post()

	@app.route('/api/weakrand-01/Handler00571', methods=['POST'])
	def Handler00571_post():
		RESPONSE = ""

		param = ""
		headers = request.headers.getlist("Handler00571")
		
		if headers:
			param = headers[0]

		import helpers.utils
		bar = helpers.utils.escape_for_html(param)

		import random
		import base64
		from helpers.utils import mysession

		num = 'Handler00571'[13:]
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

