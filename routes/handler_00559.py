from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-01/Handler00559', methods=['GET'])
	def Handler00559_get():
		return Handler00559_post()

	@app.route('/api/weakrand-01/Handler00559', methods=['POST'])
	def Handler00559_post():
		RESPONSE = ""

		param = ""
		headers = request.headers.getlist("Handler00559")
		
		if headers:
			param = headers[0]

		bar = "This should never happen"
		if 'should' in bar:
			bar = param

		import random
		from helpers.utils import mysession

		num = 'Handler00559'[13:]
		user = f'Nancy{num}'
		cookie = f'rememberMe{num}'
		value = str(random.normalvariate())[2:]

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

