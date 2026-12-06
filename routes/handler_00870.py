from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-02/Handler00870', methods=['GET'])
	def Handler00870_get():
		return Handler00870_post()

	@app.route('/api/weakrand-02/Handler00870', methods=['POST'])
	def Handler00870_post():
		RESPONSE = ""

		import helpers.separate_request
		
		wrapped = helpers.separate_request.request_wrapper(request)
		param = wrapped.get_query_parameter("Handler00870")
		if not param:
			param = ""

		map42836 = {}
		map42836['keyA-42836'] = 'a-Value'
		map42836['keyB-42836'] = param
		map42836['keyC'] = 'another-Value'
		bar = "safe!"
		bar = map42836['keyB-42836']
		bar = map42836['keyA-42836']

		import random
		import base64
		from helpers.utils import mysession

		num = 'Handler00870'[13:]
		user = f'SafeBarbara{num}'
		cookie = f'rememberMe{num}'
		value = str(base64.b64encode(random.SystemRandom().randbytes(32)))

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

