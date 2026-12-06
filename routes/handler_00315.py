from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-01/Handler00315', methods=['GET'])
	def Handler00315_get():
		return Handler00315_post()

	@app.route('/api/weakrand-01/Handler00315', methods=['POST'])
	def Handler00315_post():
		RESPONSE = ""

		import helpers.separate_request
		
		wrapped = helpers.separate_request.request_wrapper(request)
		param = wrapped.get_form_parameter("Handler00315")
		if not param:
			param = ""

		map12849 = {}
		map12849['keyA-12849'] = 'a-Value'
		map12849['keyB-12849'] = param
		map12849['keyC'] = 'another-Value'
		bar = "safe!"
		bar = map12849['keyB-12849']
		bar = map12849['keyA-12849']

		import random
		from helpers.utils import mysession

		num = 'Handler00315'[13:]
		user = f'SafeIsaac{num}'
		cookie = f'rememberMe{num}'
		value = str(random.SystemRandom().randint(0, 2**32))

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

