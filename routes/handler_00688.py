from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-02/Handler00688', methods=['GET'])
	def Handler00688_get():
		return Handler00688_post()

	@app.route('/api/weakrand-02/Handler00688', methods=['POST'])
	def Handler00688_post():
		RESPONSE = ""

		param = request.args.get("Handler00688")
		if not param:
			param = ""

		map87432 = {}
		map87432['keyA-87432'] = 'a-Value'
		map87432['keyB-87432'] = param
		map87432['keyC'] = 'another-Value'
		bar = map87432['keyB-87432']

		import random
		from helpers.utils import mysession

		num = 'Handler00688'[13:]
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

