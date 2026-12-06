from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-02/Handler00790', methods=['GET'])
	def Handler00790_get():
		return Handler00790_post()

	@app.route('/api/weakrand-02/Handler00790', methods=['POST'])
	def Handler00790_post():
		RESPONSE = ""

		values = request.args.getlist("Handler00790")
		param = ""
		if values:
			param = values[0]

		import markupsafe
		
		bar = markupsafe.escape(param)

		import random
		import base64
		from helpers.utils import mysession

		num = 'Handler00790'[13:]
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

