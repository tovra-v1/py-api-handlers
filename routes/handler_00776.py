from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-02/Handler00776', methods=['GET'])
	def Handler00776_get():
		return Handler00776_post()

	@app.route('/api/weakrand-02/Handler00776', methods=['POST'])
	def Handler00776_post():
		RESPONSE = ""

		values = request.args.getlist("Handler00776")
		param = ""
		if values:
			param = values[0]

		string75317 = 'help'
		string75317 += param
		string75317 += 'snapes on a plane'
		bar = string75317[4:-17]

		import secrets
		from helpers.utils import mysession

		num = 'Handler00776'[13:]
		user = f'SafeRobbie{num}'
		cookie = f'rememberMe{num}'
		value = str(secrets.randbelow(2**32))

		if cookie in mysession and request.cookies.get(cookie) == mysession[cookie]:
			RESPONSE += (
				f'Welcome back: {user}<br/>'
			)
		else:
			mysession[cookie] = value
			RESPONSE += (
				f'{user} has been remembered with cookie:'
				f'{cookie} whose value is: {mysession[cookie]}<br/>'
			)

		return RESPONSE

