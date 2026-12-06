from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-00/Handler00116', methods=['GET'])
	def Handler00116_get():
		return Handler00116_post()

	@app.route('/api/weakrand-00/Handler00116', methods=['POST'])
	def Handler00116_post():
		RESPONSE = ""

		param = request.form.get("Handler00116")
		if not param:
			param = ""

		bar = ''
		if param:
			bar = param.split(' ')[0]

		import random
		import base64
		from helpers.utils import mysession

		num = 'Handler00116'[13:]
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

