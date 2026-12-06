from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-00/Handler00225', methods=['GET'])
	def Handler00225_get():
		return Handler00225_post()

	@app.route('/api/weakrand-00/Handler00225', methods=['POST'])
	def Handler00225_post():
		RESPONSE = ""

		values = request.form.getlist("Handler00225")
		param = ""
		if values:
			param = values[0]

		import configparser
		
		bar = 'safe!'
		conf54571 = configparser.ConfigParser()
		conf54571.add_section('section54571')
		conf54571.set('section54571', 'keyA-54571', 'a_Value')
		conf54571.set('section54571', 'keyB-54571', param)
		bar = conf54571.get('section54571', 'keyA-54571')

		import random
		from helpers.utils import mysession

		num = 'Handler00225'[13:]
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

