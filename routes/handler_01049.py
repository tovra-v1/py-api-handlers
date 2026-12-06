from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/weakrand-03/Handler01049', methods=['GET'])
	def Handler01049_get():
		return Handler01049_post()

	@app.route('/api/weakrand-03/Handler01049', methods=['POST'])
	def Handler01049_post():
		RESPONSE = ""

		parts = request.path.split("/")
		param = parts[1]
		if not param:
			param = ""

		map9561 = {}
		map9561['keyA-9561'] = 'a-Value'
		map9561['keyB-9561'] = param
		map9561['keyC'] = 'another-Value'
		bar = "safe!"
		bar = map9561['keyB-9561']
		bar = map9561['keyA-9561']

		import random
		from helpers.utils import mysession

		num = 'Handler01049'[13:]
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

