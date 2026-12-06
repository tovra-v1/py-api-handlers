from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-02/Handler00691', methods=['GET'])
	def Handler00691_get():
		return Handler00691_post()

	@app.route('/api/weakrand-02/Handler00691', methods=['POST'])
	def Handler00691_post():
		RESPONSE = ""

		param = request.args.get("Handler00691")
		if not param:
			param = ""

		import html
		
		bar = html.escape(param)

		import secrets
		from helpers.utils import mysession

		num = 'Handler00691'[13:]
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

