from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-01/Handler00382', methods=['GET'])
	def Handler00382_get():
		return Handler00382_post()

	@app.route('/api/weakrand-01/Handler00382', methods=['POST'])
	def Handler00382_post():
		RESPONSE = ""

		param = ""
		for name in request.form.keys():
			if "Handler00382" in request.form.getlist(name):
				param = name
				break

		string81909 = 'help'
		string81909 += param
		string81909 += 'snapes on a plane'
		bar = string81909[4:-17]

		import random
		from helpers.utils import mysession

		num = 'Handler00382'[13:]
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

