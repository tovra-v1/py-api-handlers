from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-02/Handler00773', methods=['GET'])
	def Handler00773_get():
		return Handler00773_post()

	@app.route('/api/weakrand-02/Handler00773', methods=['POST'])
	def Handler00773_post():
		RESPONSE = ""

		values = request.args.getlist("Handler00773")
		param = ""
		if values:
			param = values[0]

		bar = "This should never happen"
		if 'should' in bar:
			bar = param

		import random
		from helpers.utils import mysession

		num = 'Handler00773'[13:]
		user = f'Isaac{num}'
		cookie = f'rememberMe{num}'
		value = str(random.randint(0, 2**32))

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

