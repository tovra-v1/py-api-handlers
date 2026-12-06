from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-00/Handler00223', methods=['GET'])
	def Handler00223_get():
		return Handler00223_post()

	@app.route('/api/weakrand-00/Handler00223', methods=['POST'])
	def Handler00223_post():
		RESPONSE = ""

		values = request.form.getlist("Handler00223")
		param = ""
		if values:
			param = values[0]

		import configparser
		
		bar = 'safe!'
		conf28150 = configparser.ConfigParser()
		conf28150.add_section('section28150')
		conf28150.set('section28150', 'keyA-28150', 'a-Value')
		conf28150.set('section28150', 'keyB-28150', param)
		bar = conf28150.get('section28150', 'keyB-28150')

		import random
		from helpers.utils import mysession

		num = 'Handler00223'[13:]
		user = f'Isaac{num}'
		cookie = f'rememberMe{num}'
		value = str(random.randint(0, 2**32))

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

