from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-02/Handler00862', methods=['GET'])
	def Handler00862_get():
		return Handler00862_post()

	@app.route('/api/weakrand-02/Handler00862', methods=['POST'])
	def Handler00862_post():
		RESPONSE = ""

		import helpers.separate_request
		
		wrapped = helpers.separate_request.request_wrapper(request)
		param = wrapped.get_query_parameter("Handler00862")
		if not param:
			param = ""

		bar = "This should never happen"
		if 'should' in bar:
			bar = param

		import random
		from helpers.utils import mysession

		num = 'Handler00862'[13:]
		user = f'Nancy{num}'
		cookie = f'rememberMe{num}'
		value = str(random.normalvariate())[2:]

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

