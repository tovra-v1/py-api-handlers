from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-03/Handler01185', methods=['GET'])
	def Handler01185_get():
		return Handler01185_post()

	@app.route('/api/weakrand-03/Handler01185', methods=['POST'])
	def Handler01185_post():
		RESPONSE = ""

		values = request.form.getlist("Handler01185")
		param = ""
		if values:
			param = values[0]


		import random
		import base64
		from helpers.utils import mysession

		num = 'Handler01185'[13:]
		user = f'Barbara{num}'
		cookie = f'rememberMe{num}'
		value = str(base64.b64encode(random.randbytes(32)))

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


