from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-02/Handler00777', methods=['GET'])
	def Handler00777_get():
		return Handler00777_post()

	@app.route('/api/weakrand-02/Handler00777', methods=['POST'])
	def Handler00777_post():
		RESPONSE = ""

		values = request.args.getlist("Handler00777")
		param = ""
		if values:
			param = values[0]

		import html
		
		bar = html.escape(param)

		import secrets
		from helpers.utils import mysession

		num = 'Handler00777'[13:]
		user = f'SafeRicky{num}'
		cookie = f'rememberMe{num}'
		value = str(secrets.randbits(32))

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

