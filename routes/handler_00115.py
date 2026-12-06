from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-00/Handler00115', methods=['GET'])
	def Handler00115_get():
		return Handler00115_post()

	@app.route('/api/weakrand-00/Handler00115', methods=['POST'])
	def Handler00115_post():
		RESPONSE = ""

		param = request.form.get("Handler00115")
		if not param:
			param = ""

		bar = ''
		if param:
			bar = param.split(' ')[0]

		import random
		from helpers.utils import mysession

		num = 'Handler00115'[13:]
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

