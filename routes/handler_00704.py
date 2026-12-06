from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-02/Handler00704', methods=['GET'])
	def Handler00704_get():
		return Handler00704_post()

	@app.route('/api/weakrand-02/Handler00704', methods=['POST'])
	def Handler00704_post():
		RESPONSE = ""

		param = request.args.get("Handler00704")
		if not param:
			param = ""

		bar = param

		import random
		import base64
		from helpers.utils import mysession

		num = 'Handler00704'[13:]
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

