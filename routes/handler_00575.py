from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-01/Handler00575', methods=['GET'])
	def Handler00575_get():
		return Handler00575_post()

	@app.route('/api/weakrand-01/Handler00575', methods=['POST'])
	def Handler00575_post():
		RESPONSE = ""

		param = ""
		headers = request.headers.getlist("Handler00575")
		
		if headers:
			param = headers[0]

		num = 106
		
		bar = "This should never happen" if (7*42) - num > 200 else param

		import random
		import base64
		from helpers.utils import mysession

		num = 'Handler00575'[13:]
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

