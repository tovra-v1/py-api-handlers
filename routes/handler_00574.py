from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-01/Handler00574', methods=['GET'])
	def Handler00574_get():
		return Handler00574_post()

	@app.route('/api/weakrand-01/Handler00574', methods=['POST'])
	def Handler00574_post():
		RESPONSE = ""

		param = ""
		headers = request.headers.getlist("Handler00574")
		
		if headers:
			param = headers[0]

		import markupsafe
		
		bar = markupsafe.escape(param)

		import random
		import base64
		from helpers.utils import mysession

		num = 'Handler00574'[13:]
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

