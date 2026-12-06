from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-02/Handler00792', methods=['GET'])
	def Handler00792_get():
		return Handler00792_post()

	@app.route('/api/weakrand-02/Handler00792', methods=['POST'])
	def Handler00792_post():
		RESPONSE = ""

		values = request.args.getlist("Handler00792")
		param = ""
		if values:
			param = values[0]

		string8644 = ''
		data12 = ''
		copy = string8644
		string8644 = ''
		string8644 += param
		copy += 'SomeOKString'
		bar = copy

		import random
		from helpers.utils import mysession

		num = 'Handler00792'[13:]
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

