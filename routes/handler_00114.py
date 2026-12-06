from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-00/Handler00114', methods=['GET'])
	def Handler00114_get():
		return Handler00114_post()

	@app.route('/api/weakrand-00/Handler00114', methods=['POST'])
	def Handler00114_post():
		RESPONSE = ""

		param = request.form.get("Handler00114")
		if not param:
			param = ""

		map67963 = {}
		map67963['keyA-67963'] = 'a-Value'
		map67963['keyB-67963'] = param
		map67963['keyC'] = 'another-Value'
		bar = map67963['keyB-67963']

		import random
		from helpers.utils import mysession

		num = 'Handler00114'[13:]
		user = f'Randy{num}'
		cookie = f'rememberMe{num}'
		value = str(random.getrandbits(32))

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

