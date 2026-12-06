from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-01/Handler00243', methods=['GET'])
	def Handler00243_get():
		return Handler00243_post()

	@app.route('/api/weakrand-01/Handler00243', methods=['POST'])
	def Handler00243_post():
		RESPONSE = ""

		values = request.form.getlist("Handler00243")
		param = ""
		if values:
			param = values[0]

		string30318 = ''
		data12 = ''
		copy = string30318
		string30318 = ''
		string30318 += param
		copy += 'SomeOKString'
		bar = copy

		import random
		from helpers.utils import mysession

		num = 'Handler00243'[13:]
		user = f'SafeIsaac{num}'
		cookie = f'rememberMe{num}'
		value = str(random.SystemRandom().randint(0, 2**32))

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

