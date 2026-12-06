from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-01/Handler00572', methods=['GET'])
	def Handler00572_get():
		return Handler00572_post()

	@app.route('/api/weakrand-01/Handler00572', methods=['POST'])
	def Handler00572_post():
		RESPONSE = ""

		param = ""
		headers = request.headers.getlist("Handler00572")
		
		if headers:
			param = headers[0]

		import html
		
		bar = html.escape(param)

		import random
		import base64
		from helpers.utils import mysession

		num = 'Handler00572'[13:]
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

