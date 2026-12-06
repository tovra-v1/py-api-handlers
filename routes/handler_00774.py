from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-02/Handler00774', methods=['GET'])
	def Handler00774_get():
		return Handler00774_post()

	@app.route('/api/weakrand-02/Handler00774', methods=['POST'])
	def Handler00774_post():
		RESPONSE = ""

		values = request.args.getlist("Handler00774")
		param = ""
		if values:
			param = values[0]

		string12140 = 'help'
		string12140 += param
		string12140 += 'snapes on a plane'
		bar = string12140[4:-17]

		import random
		from helpers.utils import mysession

		num = 'Handler00774'[13:]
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

