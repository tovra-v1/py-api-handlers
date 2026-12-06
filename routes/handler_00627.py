from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-02/Handler00627', methods=['GET'])
	def Handler00627_get():
		return Handler00627_post()

	@app.route('/api/weakrand-02/Handler00627', methods=['POST'])
	def Handler00627_post():
		RESPONSE = ""

		import helpers.utils
		param = ""
		
		for name in request.headers.keys():
			if name.lower() in helpers.utils.commonHeaderNames:
				continue
		
			if request.headers.get_all(name):
				param = name
				break

		import configparser
		
		bar = 'safe!'
		conf80161 = configparser.ConfigParser()
		conf80161.add_section('section80161')
		conf80161.set('section80161', 'keyA-80161', 'a_Value')
		conf80161.set('section80161', 'keyB-80161', param)
		bar = conf80161.get('section80161', 'keyA-80161')

		import random
		from helpers.utils import mysession

		num = 'Handler00627'[13:]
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

