from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-02/Handler00692', methods=['GET'])
	def Handler00692_get():
		return Handler00692_post()

	@app.route('/api/weakrand-02/Handler00692', methods=['POST'])
	def Handler00692_post():
		RESPONSE = ""

		param = request.args.get("Handler00692")
		if not param:
			param = ""

		import markupsafe
		
		bar = markupsafe.escape(param)

		import secrets
		from helpers.utils import mysession

		num = 'Handler00692'[13:]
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

