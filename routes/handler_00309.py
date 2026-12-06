from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-01/Handler00309', methods=['GET'])
	def Handler00309_get():
		return Handler00309_post()

	@app.route('/api/weakrand-01/Handler00309', methods=['POST'])
	def Handler00309_post():
		RESPONSE = ""

		import helpers.separate_request
		
		wrapped = helpers.separate_request.request_wrapper(request)
		param = wrapped.get_form_parameter("Handler00309")
		if not param:
			param = ""

		import configparser
		
		bar = 'safe!'
		conf45195 = configparser.ConfigParser()
		conf45195.add_section('section45195')
		conf45195.set('section45195', 'keyA-45195', 'a_Value')
		conf45195.set('section45195', 'keyB-45195', param)
		bar = conf45195.get('section45195', 'keyA-45195')

		import random
		from helpers.utils import mysession

		num = 'Handler00309'[13:]
		user = f'Randall{num}'
		cookie = f'rememberMe{num}'
		value = str(random.random())[2:]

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

