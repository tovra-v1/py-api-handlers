from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-02/Handler00701', methods=['GET'])
	def Handler00701_get():
		return Handler00701_post()

	@app.route('/api/weakrand-02/Handler00701', methods=['POST'])
	def Handler00701_post():
		RESPONSE = ""

		param = request.args.get("Handler00701")
		if not param:
			param = ""

		map211 = {}
		map211['keyA-211'] = 'a-Value'
		map211['keyB-211'] = param
		map211['keyC'] = 'another-Value'
		bar = "safe!"
		bar = map211['keyB-211']
		bar = map211['keyA-211']

		import random
		from helpers.utils import mysession

		num = 'Handler00701'[13:]
		user = f'SafeRandy{num}'
		cookie = f'rememberMe{num}'
		value = str(random.SystemRandom().getrandbits(32))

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

