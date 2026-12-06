from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-00/Handler00137', methods=['GET'])
	def Handler00137_get():
		return Handler00137_post()

	@app.route('/api/weakrand-00/Handler00137', methods=['POST'])
	def Handler00137_post():
		RESPONSE = ""

		param = request.form.get("Handler00137")
		if not param:
			param = ""

		map14330 = {}
		map14330['keyA-14330'] = 'a-Value'
		map14330['keyB-14330'] = param
		map14330['keyC'] = 'another-Value'
		bar = map14330['keyB-14330']

		import random
		from helpers.utils import mysession

		num = 'Handler00137'[13:]
		user = f'SafeRandall{num}'
		cookie = f'rememberMe{num}'
		value = str(random.SystemRandom().random())[2:]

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

