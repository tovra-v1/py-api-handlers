from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-01/Handler00399', methods=['GET'])
	def Handler00399_get():
		return Handler00399_post()

	@app.route('/api/weakrand-01/Handler00399', methods=['POST'])
	def Handler00399_post():
		RESPONSE = ""

		param = ""
		for name in request.form.keys():
			if "Handler00399" in request.form.getlist(name):
				param = name
				break

		import markupsafe
		
		bar = markupsafe.escape(param)

		import random
		from helpers.utils import mysession

		num = 'Handler00399'[13:]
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

