from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-02/Handler00706', methods=['GET'])
	def Handler00706_get():
		return Handler00706_post()

	@app.route('/api/weakrand-02/Handler00706', methods=['POST'])
	def Handler00706_post():
		RESPONSE = ""

		param = request.args.get("Handler00706")
		if not param:
			param = ""

		superstring = f'92794{param}abcd'
		bar = superstring[len('92794'):len(superstring)-5]

		import random
		from helpers.utils import mysession

		num = 'Handler00706'[13:]
		user = f'SafeRandall{num}'
		cookie = f'rememberMe{num}'
		value = str(random.SystemRandom().random())[2:]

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

