from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-01/Handler00400', methods=['GET'])
	def Handler00400_get():
		return Handler00400_post()

	@app.route('/api/weakrand-01/Handler00400', methods=['POST'])
	def Handler00400_post():
		RESPONSE = ""

		param = ""
		for name in request.form.keys():
			if "Handler00400" in request.form.getlist(name):
				param = name
				break

		string20434 = 'help'
		string20434 += param
		string20434 += 'snapes on a plane'
		bar = string20434[4:-17]

		import random
		from helpers.utils import mysession

		num = 'Handler00400'[13:]
		user = f'SafeNancy{num}'
		cookie = f'rememberMe{num}'
		value = str(random.SystemRandom().normalvariate())[2:]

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

